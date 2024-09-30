from pathlib import Path
import cv2
import shutil
from PIL import Image
import time
import threading


class Camera:
    def __init__(self, camNum):
        self.camNum = camNum
        self.cam = cv2.VideoCapture(self.camNum)
        # //TODO: check errors 

        self.cam.set(cv2.CAP_PROP_FPS, 30)
        self.width = 640
        self.height = 480
        self.color_mode = 'rgb'
        self.cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.isconnected = True

    def get_frame(self):
        ret, frame = self.cam.read()
        if frame is not None:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return frame
    
    def disconnect(self):
        self.cam.release()
        self.cam = None
        self.isconnected = False
    
    def __del__(self):
        if getattr(self,"isconnected", False):
            self.disconnect()
        
if __name__ == "__main__":
    print("Finding cameras...")
    possible_cams = []
    for port in Path('/dev').glob('video*'):
        camera_idx = int(str(port).replace('/dev/video', ''))
        possible_cams.append(camera_idx)
    
    cam_ids = []
    for possible_cam in possible_cams:
        cam = cv2.VideoCapture(possible_cam)
        if cam.isOpened():
            cam_ids.append(possible_cam)
            cam.release()
            
    if(len(cam_ids) == 0):
        print("No cameras found")
        exit(0)
    else:
        print("Found cameras: ", cam_ids)

    cameras = []
    for cam_idx in cam_ids:
        this_cam = Camera(cam_idx)
        cameras.append(this_cam)
        print(f"Cam: {cam_idx} connected, width: {this_cam.width}, height: {this_cam.height}, color: {this_cam.color_mode}")
    images_dir = Path("test/camtest")
    if images_dir.exists():
        shutil.rmtree(
            images_dir
        )
    images_dir.mkdir(parents=True, exist_ok=True)
    
    def takeImg(camera, n1, n2):
        print(f"taking image.{n1}, image num: {n2}")
        for i in range(15):
            image = camera.get_frame()
            time.sleep(0.1)
        image = camera.get_frame()
        if image is None:
            return
        path = Path("test/camtest") / f"cam_{n1}_frame_{n2}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        img = Image.fromarray(image)
        img.save(str(path), quality=100)

    fi = 0
    for camera in cameras:
        threading.Thread(target=takeImg, args=(camera, camera.camNum, fi)).start()
        fi+=1

        
    

    
    
