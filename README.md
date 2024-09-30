
# Project

Support for xarm environment


### APIs

1. UFactoryXarm() -> returns the arm instance with necessary setup.



### Test cameras

First of all test the cameras. Just run:
 > python camera.py

 this should create a folder named test


 ### To run the program with all the settings enabled, run this

 > python recorder.py  --test_cams --test_arms --record_n_episodes 1



 ### To visualize the dataset run this

 > python visualize_data.py --dataset_dir data --episode_idx 7