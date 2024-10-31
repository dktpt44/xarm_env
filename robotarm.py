from xarm.wrapper import XArmAPI
from errorcodes import get_error_message
import time

class UfactoryXarm:
    def __init__(self, ipaddr, nJoints, armName):
        self.ip = ipaddr
        self.arm = None

        self.gripper_limit = [0, 0]
        self.home_pose = None

        self.name = armName

        self.x_limit = [0, 0]
        self.y_limit = [0, 0]
        self.z_limit = [0, 0]

        self.pitch_limit = [0, 0]
        self.roll_limit = [0, 0]
        self.yaw_limit = [0, 0]
        self.num_joints = nJoints

    # method that initializes the arm
    def initialize(self):
        if self.arm is not None:
            print("Error: Arm already Initialized!")
            return
        self.arm = XArmAPI(self.ip, is_radian=True)
        self.arm.connect()
        retCode = self.arm.motion_enable(True)
        if self.arm.error_code != 0:
            self.arm.clean_error()
        self.set_mode_state(0, 0)
        if(retCode != 0):
            print("Error: something went wrong while enabling motion. Code: ", retCode)
            return
        self.initialize_grippers()
        self.clear_errors()

        print(f"Success: {self.name} initialized!")

    # initialize grippers
    def initialize_grippers(self):
        self.clear_errors()
        retCode = self.arm.set_gripper_mode(0)
        if(retCode != 0):
            print("Error: something went wrong while setting mode for the end effector pose. Code: ", retCode)
        self.set_gripper_position(1)

    
    # method that sets mode and state of the arm 
    def set_mode_state(self, mode_val, state_val):
        if self.arm is None:
            print(f"Error: Cannot set mode/state. {self.name} not connected!")
            return
        retCode = self.arm.set_mode(mode = mode_val)
        time.sleep(0.1)
        if(retCode != 0):
            print("Error: something went wrong while setting mode. Code: ", retCode)
        retCode = self.arm.set_state(state_val)
        if(retCode != 0):
            print("Error: something went wrong while setting state. Code: ", retCode)
        time.sleep(0.1)
        return retCode

    # test arm movement
    def test_safe_movement(self):
        if self.arm is None:
            print("Error: Cannot test arm movement. Arm not connected!")
            return
        retCode = self.set_mode_state(0, 0)
        if(retCode != 0):
            return
        retCode = self.arm.motion_enable(True)
        if(retCode != 0):
            print("Error: something went wrong while enabling motion. Code: ", retCode)
            return
        retCode = self.arm.set_position(x=100, speed=200, relative=True, wait=True)
        if(retCode != 0):
            print("Error: something went wrong while moving. Code: ", retCode)
            return
        retCode = self.arm.set_position(x=-100, speed=200, relative=True, wait=True)
        if(retCode != 0):
            print("Error: something went wrong while moving. Code: ", retCode)
            return
        
    # method that clears the errors from previous operations
    def clear_errors(self):
        if self.arm is None:
            print("Error: Cannot clear errors. Arm not connected!")
            return
        self.arm.clean_warn()
        self.arm.clean_error()
    
    # get joint angles
    def get_joint_angles(self):
        if self.arm is None:
            print("Error: Cannot get joint positions. Arm not connected!")
            return None
        retCode, angles = self.arm.get_servo_angle(is_radian=True)
        if(retCode != 0):
            print("Error: something went wrong while getting joint angles. Code: ", retCode)
            return None
        return angles[:self.num_joints]

    # set joint angles
    def set_joint_angles(self, angles):
        if self.arm is None:
            print("Error: Cannot set joint positions. Arm not connected!")
            return
        self.clear_errors()
        retCode = self.arm.set_servo_angle(angle=angles, speed=0.35, wait=False, is_radian=True)
        if(retCode != 0):
            print("Error: something went wrong while setting joint angles. Code: ", retCode)
        return retCode
    
    # set teach sensitivity
    def set_teach_sensitivity(self, sensitivity):
        if self.arm is None:
            print("Error: Cannot set teach sensitivity. Arm not connected!")
            return
        retCode = self.arm.set_teach_sensitivity(sensitivity)
        if(retCode != 0):
            print("Error: something went wrong while setting teach sensitivity. Code: ", retCode)
        return retCode

    # get end effector pose
    def get_gripper_position(self):
        if self.arm is None:
            print("Error: Cannot get end effector pose. Arm not connected!")
            return None
        retCode, pose = self.arm.get_gripper_position()
        if(retCode != 0):
            print("Error: something went wrong while getting end effector pose. Code: ", retCode)
            return None
        # normalize pose

        return (pose - self.gripper_limit[0])/(self.gripper_limit[1] - self.gripper_limit[0]) 
    
    # set end effector pose
    def set_gripper_position(self, pose, speed=5000):
        #unnormalize pose
        pose = pose * (self.gripper_limit[1] - self.gripper_limit[0]) + self.gripper_limit[0]
        if pose < self.gripper_limit[0]:
            print(f"Warn: Pose {pose} out of limits. Setting to {self.gripper_limit[0]}")
            pose = self.gripper_limit[0]
        elif pose > self.gripper_limit[1]:
            print(f"Warn: Pose {pose} out of limits. Setting to {self.gripper_limit[1]}")
            pose = self.gripper_limit[1]

        if self.arm is None:
            print("Error: Cannot set end effector pose. Arm not connected!")
            return
        if pose > 200 and pose < 500: # fix for closing the gripper can be removed.
            pose = 200
        retCode = self.arm.set_gripper_position(pose, speed=speed, wait=False)
        if(retCode != 0):
            print("Error: something went wrong while setting end effector pose. Code: ", retCode)
    
    def open_gripper(self):
        self.set_mode_state(0, 0)
        self.set_gripper_position(1)

    def close_gripper(self):
        self.set_mode_state(0, 0)
        self.set_gripper_position(0)

    # move to home
    def move_to_home(self):
        print(f"Moving arm {self.name} to home...")
        if self.arm is None:
            print("Error: Cannot go home. Arm not connected!")
            return
        if not self.arm.connected:
            self.arm.connect()
        self.set_mode_state(0, 0)
        self.set_joint_angles(self.home_pose)

    # robot emergency stop
    def emergency_stop(self):
        self.arm.set_state(4)
        self.arm.motion_enable(False)
        self.arm.emergency_stop()
        print("Emergency stop!")

class ArmEightFifty(UfactoryXarm):
    def __init__(self,ip, dof, name):
        super().__init__(ip, dof, name)

        self.gripper_limit = [-10, 850]
        self.home_pose = [-0.019878, 0.835816, -0.756479, -0.044317, -1.170044, -0.022099]

class ArmXarmSeven(UfactoryXarm):
    def __init__(self, ip, dof, name):
        super().__init__(ip, dof, name)

        self.gripper_limit = [-10, 850]
        self.home_pose = [-0.148351, -0.949384, 0.087334, 1.331548, 0.007085, 1.731512, -0.00870]
 

    
