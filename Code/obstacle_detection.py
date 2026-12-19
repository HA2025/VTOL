import sys
import time
import cv2
from ultralytics import YOLO

# 0: person, 1: bicycle, 2: car, 3:motorcycle, 5: bus, 7: truck, 15: cat, 16: dog
HAZARD_CLASS_IDS = {0, 1, 2, 3, 5, 7, 15, 16}
CLEAR_FRAMES = 15


class payLoadDrop:
    def__init_(self, model_path="yolov8n.onnx", conf_threshold=0.45):
    print(f"model: {model_path} is being loaded.")
    try:
        self.model = YOLO(model_path, task="detect")
    except Exception as error:
        print(f"Could not load moddel '{model_path}': {error}")
        sys.exit(1)
