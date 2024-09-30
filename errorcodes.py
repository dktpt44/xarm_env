def get_error_message(self, sectionCode,  errorCode):
    # API Code
    if sectionCode == 1:
        if errorCode == -12:
            return "run blockly app exception."
        elif errorCode == -11:
            return "convert blockly app to pythen exception."
        elif errorCode == -9:
            return "emergency stop."
        elif errorCode == -8:
            return "out of range."
        elif errorCode == -7:
            return "joint angle limit."
        elif errorCode == -6:
            return "cartesian pos limit."
        elif errorCode == -5:
            return "revesed, no use."
        elif errorCode == -4:
            return "command is not exist."
        elif errorCode == -2:
            return "xArm is not ready, may be the motion is not enable or not set state."
        elif errorCode == -1:
            return "xArm is disconnect or not connect."
        elif errorCode == 0:
            return "success."
        elif errorCode == 1:
            return "there are errors that have not been cleared."
        elif errorCode == 2:
            return "there are warnings that have not been cleared."
        elif errorCode == 3:
            return "get response timeout."
        elif errorCode == 4:
            return "tcp reply length error."
        elif errorCode == 5:
            return "tcp reply number error."
        elif errorCode == 6:
            return "tcp protocol flag error."
        elif errorCode == 7:
            return "tcp reply command and send command do not match."
        elif errorCode == 8:
            return "send command error, may be network exception."
        elif errorCode == 9:
            return "state is not ready to move."
        elif errorCode == 10:
            return "the result is invalid."
        elif errorCode == 11:
            return "other error."
        elif errorCode == 12:
            return "parameter error."
        elif errorCode == 20:
            return "host id error."
        elif errorCode == 21:
            return "modbus baudrate not supported."
        elif errorCode == 22:
            return "modbus baudrate not correct."
        elif errorCode == 23:
            return "modbus reply length error."
        elif errorCode == 31:
            return "trajectory read/write failed."
        elif errorCode == 32:
            return "trajectory read/write timeout."
        elif errorCode == 33:
            return "playback trajectory timeout."
        elif errorCode == 34:
            return "playback trajectory failed."
        elif errorCode == 41:
            return "wait to set suction cup timeout."
        elif errorCode == 80:
            return "linear track has error."
        elif errorCode == 81:
            return "linear track sci is low."
        elif errorCode == 82:
            return "linear track is not init."
        elif errorCode == 100:
            return "wait finish timeout."
        elif errorCode == 101:
            return "too many consecutive failed tests."
        elif errorCode == 102:
            return "end effector has error."
        elif errorCode == 103:
            return "end effector is not enabled."
        elif errorCode == 129:
            return "(standard modbus tcp)illegal/unsupported function code."
        elif errorCode == 120:
            return "(standard modbus tcp)illegal target address."
        elif errorCode == 131:
            return "(standard modbus tcp)exection of requested data."
        else:
            return "Unknown error code."
    
    # Controller Warn Code
    elif sectionCode == 2:
        if errorCode == 11:
            return "uxbux que is full."
        elif errorCode == 12:
            return "parameter error."
        elif errorCode == 13:
            return "the instruction does not exist."
        elif errorCode == 14:
            return "command has no solution."
        elif errorCode == 15:
            return "modbus cmd full."
        else:
            return "Unknown warn code."
        
    # Controller Error Code
    elif sectionCode == 3:
        if errorCode == 1:
            return "The Emergency Stop Button is pushed."
        elif errorCode == 2:
            return "The Emergency IO of the Control Box is triggered."
        elif errorCode == 3:
            return "The Emergency Stop Button of the Three-state Switch is pressed."
        elif errorCode == 10:
            return "Servo motor error."
        elif errorCode == 11:
            return "Servo motor 1 error."
        elif errorCode == 12:
            return "Servo motor 2 error."
        elif errorCode == 13:
            return "Servo motor 3 error."
        elif errorCode == 14:
            return "Servo motor 4 error."
        elif errorCode == 15:
            return "Servo motor 5 error."
        elif errorCode == 16:
            return "Servo motor 6 error."
        elif errorCode == 17:
            return "Servo motor 7 error."
        elif errorCode == 18:
            return "Force Torque Sensor Communication Error."
        elif errorCode == 19:
            return "End Module Communication Error."
        elif errorCode == 21:
            return "Kinematic Error."
        elif errorCode == 22:
            return "Self-Collision Error."
        elif errorCode == 23:
            return "Joints Angle Exceed Limit."
        elif errorCode == 24:
            return "Speed Exceeds Limit."
        elif errorCode == 25:
            return "Planning Error."
        elif errorCode == 26:
            return "Linux RT Error."
        elif errorCode == 27:
            return "Command Reply Error."
        elif errorCode == 28:
            return "End Module Communication Error."
        elif errorCode == 29:
            return "Other Errors."
        elif errorCode == 30:
            return "Feedback Speed Exceeds limit."
        elif errorCode == 31:
            return "Collision Caused Abnormal Current."
        elif errorCode == 32:
            return "Three-point drawing circle calculation error."
        elif errorCode == 33:
            return "Controller GPIO error."
        elif errorCode == 34:
            return "Recording Timeout."
        elif errorCode == 35:
            return "Safety Boundary Limit."
        elif errorCode == 36:
            return "The number of delay commands exceeds the limit."
        elif errorCode == 37:
            return "Abnormal movement in Manual Mode."
        elif errorCode == 38:
            return "Abnormal Joint Angle."
        elif errorCode == 39:
            return "Abnormal Communication Between Master and Slave IC of Power Board."
        elif errorCode == 40:
            return "No IK available."
        elif errorCode == 50:
            return "Six-axis Force Torque Sensor read error."
        elif errorCode == 51:
            return "Six-axis Force Torque Sensor set mode error."
        elif errorCode == 52:
            return "Six-axis Force Torque Sensor set zero error."
        elif errorCode == 53:
            return "Six-axis Force Torque Sensor is overloaded or the reading exceeds the limit."
        elif errorCode == 110:
            return "Robot Arm Base Board Communication Error."
        elif errorCode == 111:
            return "Control Box External 485 Device Communication Error."
        else:
            return "Unknown error code."
        
    # Servo Error Code
    elif sectionCode == 4:
        if errorCode == 10:
            return "Current Detection Error."
        elif errorCode == 11:
            return "Joint Current Overlimit."
        elif errorCode == 12:
            return "Joint Speed Overlimit."
        elif errorCode == 14:
            return "Position Command Overlimit."
        elif errorCode == 15:
            return "Joints Overheat."
        elif errorCode == 16:
            return "Encoder Initialization Error."
        elif errorCode == 17:
            return "Single Ring Encoder Error."
        elif errorCode == 18:
            return "Multi-turn Encoder Error."
        elif errorCode == 19:
            return "Low Battery Voltage."
        elif errorCode == 20:
            return "Driver IC Hardware Error."
        elif errorCode == 21:
            return "Driver IC Initialization Error."
        elif errorCode == 22:
            return "Encoder Configuration Error."
        elif errorCode == 23:
            return "Large Motor Position Deviation."
        elif errorCode == 26:
            return "Joint N Positive Overrun."
        elif errorCode == 27:
            return "Joint N Negative Overrun."
        elif errorCode == 28:
            return "Joint Commands Error."
        elif errorCode == 33:
            return "Drive Overloaded."
        elif errorCode == 34:
            return "Motor Overload."
        elif errorCode == 35:
            return "Motor Type Error."
        elif errorCode == 36:
            return "Driver Type Error."
        elif errorCode == 39:
            return "Joint Voltage Overload."
        elif errorCode == 40:
            return "Joint Voltage Insufficient."
        elif errorCode == 49:
            return "EEPROM Read and Write Error."
        elif errorCode == 52:
            return "Motor Angle Initialization Error."
        else:
            return "Unknown drive error code."

    # Gripper Error Code
    elif sectionCode == 5:
        if errorCode == 9:
            return "Gripper Current Detection Error."
        elif errorCode == 11:
            return "Gripper Current Overlimit."
        elif errorCode == 12:
            return "Gripper Speed Overlimit."
        elif errorCode == 14:
            return "Gripper Position Command Overlimit."
        elif errorCode == 15:
            return "Gripper EEPROM Read and Write Error."
        elif errorCode == 20:
            return "Gripper Driver IC Hardware Error."
        elif errorCode == 21:
            return "Gripper Driver IC Initialization Error."
        elif errorCode == 23:
            return "Gripper Large Motor Position Deviation."
        elif errorCode == 25:
            return "Gripper Command Over Software Limit."
        elif errorCode == 26:
            return "Gripper Feedback Position Software Limit."
        elif errorCode == 33:
            return "Gripper Drive Overloaded."
        elif errorCode == 34:
            return "Gripper Motor Overload."
        elif errorCode == 36:
            return "Gripper Driver Type Error."
        else:
            return "Unknown gripper error code."        

    # Bio Gripper Error Code
    elif sectionCode == 6:
        if errorCode == 11:
            return "BIO Gripper Current Overlimit."
        elif errorCode == 12:
            return "The object slipped from the BIO Gripper."
        else:
            return "Unknown BIO gripper error code."

    # Linear Motor Error Code (linear rail from ufactory)
    elif sectionCode == 7:
        if errorCode == 10:
            return "Linear Motor Current Detection Error."
        elif errorCode == 11:
            return "Linear Motor Current Overlimit."
        elif errorCode == 12:
            return "Linear Motor Speed Overlimit."
        elif errorCode == 13:
            return "Linear Motor Large Motor Position Deviation."
        elif errorCode == 14:
            return "Linear Motor Position Command Overlimit."
        elif errorCode == 20:
            return "Linear Motor Driver IC Hardware Error."
        elif errorCode == 21:
            return "Linear Motor Driver IC Initialization Error."
        elif errorCode == 25:
            return "Linear Motor Command Over Software Limit."
        elif errorCode == 26:
            return "Linear Motor Feedback Position Software Limit."
        elif errorCode == 33:
            return "Linear Motor Drive Overloaded."
        elif errorCode == 34:
            return "Linear Motor Motor Overload."
        elif errorCode == 35:
            return "Linear Motor type error."
        elif errorCode == 36:
            return "Linear Motor Driver Type Error."
        elif errorCode == 39:
            return "Linear Motor over voltage."
        elif errorCode == 40:
            return "Linear Motor undervoltage."
        elif errorCode == 49:
            return "Linear Motor EEPROM Read and Write Error."
        else:
            return "Unknown Linear Motor error code."       

    # Six-axis Force Torque Sensor Error Code
    elif sectionCode == 8:
        if errorCode == 64:
            return "Six-axis Force Torque Sensor Communication Failure."
        elif errorCode == 65:
            return "The Data Collected by the Six-axis Force Torque Sensor is Abnormal."
        elif errorCode == 66:
            return "Six-axis Force Torque Sensor X-direction Torque Exceeds Limit."
        elif errorCode == 67:
            return "Six-axis Force Torque Sensor Y-direction Torque Exceeds Limit."
        elif errorCode == 68:
            return "Six-axis Force Torque Sensor Z-direction Torque Exceeds Limit."
        elif errorCode == 69:
            return "Six-axis Force Torque Sensor Tx Torque Exceeds Limit."
        elif errorCode == 70:
            return "Six-axis Force Torque Sensor Ty-direction Torque Exceeds Limit."
        elif errorCode == 71:
            return "Six-axis Force Torque Sensor Tz-direction Torque Exceeds Limit."
        elif errorCode == 73:
            return "Six-axis Force Torque Sensor Failed to Initialize."
        else:
            return "Unknown Six-axis Force Torque Sensor error code."   

    # End Module Error Code
    else:
        return "Unknown section code."     
