from xarm.wrapper import XArmAPI
from robotarm import ArmEightFifty, ArmXarmSeven
from camera import Camera

import collections
import matplotlib.pyplot as plt
import threading
import sys
import time
import numpy as np
import random

from tqdm import tqdm

import IPython
e = IPython.embed

random.seed(42)

class RobotEnv:
  def __init__(self, arm_one_details, arm_two_details: None, camera: None, frequency_update=0.05):
    self.arm_left = None
    self.arm_right = None
    self.frequency_update = frequency_update
    self.cameras = []

    # initialize first arm 
    if arm_one_details is not None:
      print("\nInitializing left arm...")
      if arm_one_details['type'] == 'ArmEightFifty':
        self.arm_left = ArmEightFifty(arm_one_details['ip'], arm_one_details['dof'], arm_one_details['name'])
      elif arm_one_details['type'] == 'ArmXarmSeven':
        self.arm_left = ArmXarmSeven(arm_one_details['ip'], arm_one_details['dof'], arm_one_details['name'])
      else:
        print("Error: Invalid arm type")
        sys.exit(1)
      self.arm_left.initialize()
    else:
      print("Error: No arm details provided")
      sys.exit(1)

    # initialize second arm
    if arm_two_details is not None:
      print("\nInitializing right arm...")
      if arm_two_details['type'] == 'ArmEightFifty':
        self.arm_right = ArmEightFifty(arm_two_details['ip'], arm_two_details['dof'], arm_two_details['name'])
      elif arm_two_details['type'] == 'ArmXarmSeven':
        self.arm_right = ArmXarmSeven(arm_two_details['ip'], arm_two_details['dof'], arm_two_details['name'])
      else:
        print("Error: Invalid arm type")
        sys.exit(1)
      self.arm_right.initialize()
    
    # initialize cameras 
    if camera is not None:
      for camx in camera:
        camera1 = Camera(camx['id'])
        self.cameras.append({'name':camx['name'], 'camera':camera1})

  def testArm(self):
    self.arm_left.test_safe_movement()
    if self.arm_right is not None:
      self.arm_right.test_safe_movement()

  def moveToHome(self):
    self.arm_left.move_to_home()
    if self.arm_right is not None:
      self.arm_right.move_to_home()
    time.sleep(1)
    
  
  def manipulateGripper(self, key):
      if key == 'a':
        self.arm_left.close_gripper()
        
      elif key == 'f':
        self.arm_left.open_gripper()

      elif key == 'j':
        if self.arm_right is not None:
          self.arm_right.close_gripper()

      elif key == 'l':
        if self.arm_right is not None:
          self.arm_right.open_gripper()

      else:
          print("Invalid key")
  
  # function that displays all the images from the connected camera 
  def view_camera_images(self):
    print("Setting focus and capture images ...")
    def initilize_cams(camera):
      for i in range(10):
        image = camera.get_frame()
        time.sleep(0.1)
    for cam in self.cameras:
      threading.Thread(target=initilize_cams, args=(cam['camera'],)).start()
    
    time.sleep(2)

    allImages = []
    for cam in self.cameras:
      allImages.append({'name':cam['name'], 'image':cam['camera'].get_frame()})
    
    print("Displaying images ...")

    #display all four images side by side
    fig, axes = plt.subplots(1, len(allImages), figsize=(15, 5))
    for ax, img in zip(axes, allImages):
      ax.imshow(img['image'])
      ax.set_title(img['name'])
      ax.axis('off')
    plt.show()

    print("Done!")

  # function to get qpos
  def get_qpos(self):
    lfJ = self.arm_left.num_joints
    la_raw = self.arm_left.get_joint_angles()
    la = la_raw[:lfJ]

    rtJ = None
    if self.arm_right is not None:
      rtJ = self.arm_right.num_joints
      ra_raw = self.arm_right.get_joint_angles()
      ra = ra_raw[:rtJ]
      rg = [self.arm_right.get_gripper_position()]
    lg = [self.arm_left.get_gripper_position()]

    retVal = None
    if rtJ is None:
      retVal = np.concatenate([la, lg])
    else:
      retVal = np.concatenate([la, lg, ra, rg])
    return retVal
  
  # function to get images from the cameras
  def get_images(self):
    image_dict = dict()
    for cam in self.cameras:
      image_dict[cam['name']] = cam['camera'].get_frame()
    return image_dict

  # get the current observation from the environment
  def get_observation(self):
    obs = collections.OrderedDict()
    obs['qpos'] = self.get_qpos()
    obs['images'] = self.get_images()
    return obs

  # function that records the trajectory of both arms for replaying 
  def record_episode(self, episode_len):
    self.arm_left.arm.motion_enable(True)
    if self.arm_right is not None:
      self.arm_right.arm.motion_enable(True)

    self.arm_left.set_mode_state(0, 0)

    if self.arm_right is not None:
      self.arm_right.set_mode_state(0,0)

    self.arm_left.set_mode_state(2,0)

    if self.arm_right is not None:
      self.arm_right.set_mode_state(2,0)

    # self.arm_left.set_teach_sensitivity(1)
    # if self.arm_right is not None:
    #   self.arm_right.set_teach_sensitivity(1)
    print("Recording started ...")
    actions = []

    for t in tqdm(range(episode_len)):
      lfJ = self.arm_left.num_joints
      rtJ = 0
      numGrips = 1

      if self.arm_right is not None:
        rtJ = self.arm_right.num_joints
        numGrips = 2

      action = np.zeros(lfJ + rtJ + numGrips) # 6 joints left, 7 joints right, 2 grippers
      action[:lfJ] = self.arm_left.get_joint_angles()
      action[lfJ] = self.arm_left.get_gripper_position()

      if self.arm_right is not None:
        action[lfJ+1:lfJ+rtJ+1] = self.arm_right.get_joint_angles()
        action[-1] = self.arm_right.get_gripper_position()
      time.sleep(self.frequency_update)
      actions.append(action)
    
    self.arm_left.set_mode_state(0,0)

    if self.arm_right is not None:
      self.arm_right.set_mode_state(0,0)
    print("Joints record number: ", len(actions))
    return actions

  def replay_episode(self, actions):
    # reset cam 
    for i in range(10):
      dummy = self.get_observation()
      time.sleep(self.frequency_update)

    # set to playback mode
    self.arm_left.set_mode_state(6,0)
    if self.arm_right is not None:
      self.arm_right.set_mode_state(6,0)
    print("Playing back the recorded trajectory ...")

    obs = []
    for t in tqdm(range(len(actions))):
      action = actions[t]
      lfJ = self.arm_left.num_joints
      rtJ = 0
      if self.arm_right is not None:
        rtJ = self.arm_right.num_joints
      self.arm_left.set_joint_angles(action[:lfJ])
      if self.arm_right is not None:
        self.arm_right.set_joint_angles(action[lfJ+1:lfJ+rtJ+1])
      self.arm_left.set_gripper_position(action[lfJ])
      if self.arm_right is not None:
        self.arm_right.set_gripper_position(action[-1])
      time.sleep(self.frequency_update)
      obs.append(self.get_observation())
    return obs
  
  def prep_for_eval(self):
    self.arm_left.set_mode_state(6,0)
    if self.arm_right is not None:
      self.arm_right.set_mode_state(6,0)
    
    self.arm_left.initialize_grippers()
    if self.arm_right is not None:
      self.arm_right.initialize_grippers()

  def step(self, action):
    lfJ = self.arm_left.num_joints
    rtJ = 0
    if self.arm_right is not None:
      rtJ = self.arm_right.num_joints

    self.arm_left.set_joint_angles(action[:lfJ])
    if self.arm_right is not None:
      self.arm_right.set_joint_angles(action[lfJ+1:lfJ+rtJ+1])
    self.arm_left.set_gripper_position(action[lfJ])
    if self.arm_right is not None:
      self.arm_right.set_gripper_position(action[-1])
    # time.sleep(self.frequency_update)
    # return self.get_observation()

  def reset(self):
    self.moveToHome()
    self.arm_left.open_gripper()
    if self.arm_right is not None:
      self.arm_right.open_gripper()
    time.sleep(0.5)
    return
    # TODO: reset the environment, clear all errors, print if there were issues previously 



"""
Traditional recording:

    # def lft_traj():
    #   self.arm_left.arm.start_record_trajectory()
    #   time.sleep(episode_len)
    #   self.arm_left.arm.stop_record_trajectory()
    #   self.arm_left.arm.save_record_trajectory("left_arm_trajectory.traj")
    #   time.sleep(1)
    #   self.arm_left.set_mode_state(0,0)
    # def rght_traj():
    #   self.arm_right.arm.start_record_trajectory()
    #   time.sleep(episode_len)
    #   self.arm_right.arm.stop_record_trajectory()
    #   self.arm_right.arm.save_record_trajectory("right_arm_trajectory.traj")
    #   print("Saving the recording ...")
    #   time.sleep(1)
    #   self.arm_right.set_mode_state(0,0)
    # left_th = threading.Thread(target=lft_traj)
    # right_th = threading.Thread(target=rght_traj)
    # right_th.start()
    # left_th.start()



Traditional replaying:
    # def play_lft():
    #   self.arm_left.arm.load_trajectory("left_arm_trajectory.traj")
    #   self.arm_left.arm.playback_trajectory()
    # def play_rght():
    #   self.arm_right.arm.load_trajectory("right_arm_trajectory.traj")
    #   self.arm_right.arm.playback_trajectory()
    # left_th = threading.Thread(target=play_lft)
    # right_th = threading.Thread(target=play_rght)
    # left_th.start()
    # right_th.start()

"""