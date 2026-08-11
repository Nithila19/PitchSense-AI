import cv2
import os

video_path = "dataset/videos/Wooden Bat Hits - Sound Effect for editing.mp4"

# Bat hit timestamps (seconds)
timestamps = [0.26, 1.65, 2.96, 4.54]

cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)

os.makedirs("frames", exist_ok=True)

for i, t in enumerate(timestamps):
    frame_number = int(t * fps)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

    success, frame = cap.read()

    if success:
        filename = f"frames/hit_{i+1}.jpg"
        cv2.imwrite(filename, frame)
        print(f"✅ Saved: {filename}")
    else:
        print(f"❌ Couldn't read frame at {t} sec")

cap.release()

print("Finished!")