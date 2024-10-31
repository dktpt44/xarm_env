import argparse
import os
import h5py
import subprocess

# from pynput import keyboard
import time
from robot_env import RobotEnv
# import threading
# import subprocess

one_ep_len = 400
# camera_names = ['cam_left', 'cam_top', 'cam_front'] # for single arm

camera_names = ['cam_left', 'cam_right', 'cam_top', 'cam_front'] # for bimanual

# action_space = 8

action_space = 15 # for bimanual

frequency_update = 0.05

def check_dir(dir):
  if not os.path.exists(dir):
    os.makedirs(dir)
    return 0
  else:
    files = os.listdir(dir)
    n_files = len(files)
    print(f"\nFound {n_files} episodes in {dir}.")
    return n_files

def main(args):
  print("Welcome! \nUser input: ", args)

  user_dir = args['data_dir']
  epi_start_index = check_dir(user_dir)
  curr_episode_index = epi_start_index
  n_episodes = args['record_n_episodes']
  print(f"\nTask: Record {n_episodes} episodes, storing in: {user_dir} starting n: {curr_episode_index}.")

  env = RobotEnv(
     {'ip':"192.168.1.202",'type':'ArmEightFifty', 'dof': 6, 'name':'Xarm850'}, 
     {'ip':'192.168.1.215', 'type':'ArmXarmSeven', 'dof': 7, 'name': 'Xarm7'}, 
     [{'name':'cam_left', 'id': 18},{'name':'cam_right', 'id': 12},{'name':'cam_top', 'id': 2},{'name':'cam_front', 'id': 0}],
     frequency_update=frequency_update
     )

  # env = RobotEnv(
  #    {'ip':'192.168.1.215', 'type':'ArmXarmSeven', 'dof': 7, 'name': 'Xarm7'}, 
  #    None,
  #    [{'name':'cam_left', 'id': 18},{'name':'cam_right', 'id': 12},{'name':'cam_top', 'id': 2},{'name':'cam_front', 'id': 0}],
  #    frequency_update
  #    ) # for single arm
  
  print("\nPress enter to move arm to home position.", end=" ")
  inKey = input()
  env.moveToHome()
  time.sleep(1)

  if args['test_cams']:
    print("\nNow press enter to view camera images", end=" ")
    inKey = input()
    env.view_camera_images()

  if args['test_arms']:
    print("\nNow press enter to test the movement.", end=" ")
    inKey = input()
    env.testArm()

  while (n_episodes + epi_start_index) > curr_episode_index:
    print(f"\nPress enter to record episode index: {curr_episode_index}, ({curr_episode_index - epi_start_index + 1}/{n_episodes})", end=" ")

    inKey = input()
    env.reset()

    print("Please wait...")
    actions = env.record_episode(one_ep_len)

    # test whether user wants to play the trajectory
    print("\n Trajectory recorded. \n Type 'yes' to confirm trajectory, 'no' to discard it and record again.")

    while True:
      inKey = input()
      if inKey == 'yes' or inKey == 'no':
        break
      else:
        print("Invalid Input.")
    
    if inKey == 'no':
      print(f"Episode {curr_episode_index} discarded. Please redo the episode manually first.")
      continue

    print("Confirmed.")

    print("\nNow press enter to play the trajectory, while recording camera", end=" ")
    inKey = input()

    env.reset()
    all_obs = env.replay_episode(actions)

    print("Replay complete. \n Type 'yes' to save, 'no' to discard and re-record, 'Replay' to replay.")
    while True:
      inKey = input()
    
      if inKey == 'yes':
        data_dict = {
          '/action': [],
          '/observations/qpos': []
        }
        for cam_name in camera_names:
          data_dict[f'/observations/images/{cam_name}'] = []


        while actions:
          action = actions.pop(0)
          data_dict['/action'].append(action)
          obs_one = all_obs.pop(0)
          data_dict['/observations/qpos'].append(obs_one['qpos'])
          for cam_name in camera_names:
            data_dict[f'/observations/images/{cam_name}'].append(obs_one['images'][cam_name])

        with h5py.File(f'{user_dir}/episode_{curr_episode_index}.hdf5', 'w', rdcc_nbytes=1024**2*2) as f:
          obs = f.create_group('observations')
          image = obs.create_group('images')
          for cam_name in camera_names:
            _ = image.create_dataset(cam_name, (one_ep_len, 480, 640, 3), dtype='uint8', chunks=(1, 480, 640, 3))
          _ = obs.create_dataset('qpos', (one_ep_len, action_space))
          _ = f.create_dataset('action', (one_ep_len, action_space))

          for name, array in data_dict.items():
            f[name][...] = array

        curr_episode_index += 1
        print(f"Episode {curr_episode_index} saved.")
        env.moveToHome()
        # // create video 
        vidcmd = f'python visualize_data.py --dataset_dir {user_dir} --episode_idx {curr_episode_index - 1} --frequency_update {frequency_update}'
        # subprocess.Popen(['gnome-terminal', '--', 'python3', '-c', f'from __main__ import vidcmd; vidcmd()'])
        subprocess.Popen(['gnome-terminal', '--', 'bash', '-c', vidcmd])
        # wait for the process to finish 
        break

      elif inKey == 'replay':
        print("\nNow press enter to play the trajectory, while recording camera", end=" ")
        inKey = input()

        env.reset()
        all_obs = env.replay_episode(actions)
        print("Replay complete. \n Type 'yes' or 'no' to save or discard the episode. Type 'replay' to replay the episode.")

      elif inKey == 'no':
        env.moveToHome()

        print(f"Episode {curr_episode_index} discarded. Please redo the episode manually first.")
        break

      else:
        print("Invalid input.")
    # out of while loop

  
  print("\nAll episodes recorded. Press enter to exit.", end=" ")
  inKey = input()
  # env.close()



if __name__ == '__main__':
  parser = argparse.ArgumentParser(description='Xarm utility module with support for bimanual manipulation.')
  parser.add_argument('--test_cams', required=False, help='Test the cameras.', action='store_true', default=False)
  parser.add_argument('--test_arms', required=False, help='Test the arm movement.', action='store_true', default=False)
  parser.add_argument('--record_n_episodes', required=True, type=int, help='How many episodes to record in this run.')
  parser.add_argument('--data_dir', required=False, type=str, help='Directory to save the recorded data.', default='data')
  # to do stuff
  main(vars(parser.parse_args()))





"""
===========================================================
# TODO in the future
  # print("\nNow press enter to open interface for gripper handler.", end=" ")
  # inKey = input()

  # def gripper_handler():
  #   def on_press(key):
  #     try:
  #       env.manipulateGripper(key.char)

  #     except AttributeError:
  #         print(f'', end="")
      
  #   print("\nInitializing gripper controller...")
  #   # self.grippercontroller = GripperController(self.arm_left, self.arm_right)
  #   print("-"*50)
  #   print("a: close gripper of left arm")
  #   print("f: open gripper of left arm")
  #   print()
  #   print("j: close gripper of right arm")
  #   print("l: open gripper of right arm")
  #   print("-"*50)
  #   print()

  #   with keyboard.Listener(on_press=on_press) as listener:
  #     listener.join()

  # subprocess.Popen(['gnome-terminal', '--', 'python3', '-c', f'from __main__ import gripper_handler; gripper_handler())'])

===========================================================
"""