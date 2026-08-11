from ultralytics import YOLO
import cv2
import os

model = YOLO("yolov8n.pt")

input_folder = "frames"
output_folder = "output_filtered"

os.makedirs(output_folder, exist_ok=True)

# COCO class IDs
PERSON = 0
SPORTS_BALL = 32
BASEBALL_BAT = 34

for image_name in os.listdir(input_folder):

    image_path = os.path.join(input_folder, image_name)

    image = cv2.imread(image_path)

    results = model(image)

    annotated = image.copy()

    for box in results[0].boxes:

        cls = int(box.cls[0])

        if cls in [PERSON, SPORTS_BALL, BASEBALL_BAT]:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            label = model.names[cls]

            cv2.rectangle(annotated, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(
                annotated,
                label,
                (x1, y1-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

    cv2.imwrite(os.path.join(output_folder, image_name), annotated)

    print(f"✅ {image_name}")

print("Finished!")