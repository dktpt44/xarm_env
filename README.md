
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


 ### To train model

 python imitate_episodes.py --ckpt_dir data/ckpt --policy_class ACT --kl_weight 10 --chunk_size 100 --hidden_dim 512 --batch_size 8 --dim_feedforward 3200 --num_epochs 3000  --lr 1e-5 --seed 0