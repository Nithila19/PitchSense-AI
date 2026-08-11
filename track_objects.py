from ultralytics import YOLO
import cv2
import os

# Load YOLO model
model = YOLO("yolov8n.pt")

input_folder = "frames"

# COCO class IDs
PERSON = 0
SPORTS_BALL = 32
BASEBALL_BAT = 34

for image_name in os.listdir(input_folder):

    image_path = os.path.join(input_folder, image_name)

    image = cv2.imread(image_path)

    results = model(image)

    print(f"\n----- {image_name} -----")

    for box in results[0].boxes:

        cls = int(box.cls[0])

        if cls in [PERSON, SPORTS_BALL, BASEBALL_BAT]:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            label = model.names[cls]

            print(f"{label}: ({x1}, {y1}) -> ({x2}, {y2})")
            