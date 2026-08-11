# 🏏 PitchSense AI

## AI-Based Cricket Event Detection System Using YOLOv8 and Computer Vision

PitchSense AI is an intelligent cricket video analysis system that uses Computer Vision and YOLOv8 to detect and analyze important cricket events. The project identifies players, bats, and balls from cricket videos, tracks ball movement, estimates ball speed, and performs event analysis automatically.


## 📌 Project Overview

This project aims to automate cricket video analysis using Artificial Intelligence. It processes a cricket video, extracts important frames, detects cricket objects, and provides event-based analysis such as ball movement and object interaction.


## ✨ Features

- 🎥 Video Processing
- 🖼️ Automatic Frame Extraction
- 🤖 YOLOv8 Object Detection
- 👤 Player Detection
- 🏏 Bat Detection
- ⚾ Ball Detection
- 📍 Object Tracking
- 📏 Ball Movement Calculation
- 🚀 Ball Speed Estimation
- 📊 Cricket Event Analysis
- 💾 Output Image Generation


## 🛠️ Technologies Used

- Python
- OpenCV
- YOLOv8 (Ultralytics)
- NumPy
- Computer Vision
- Artificial Intelligence


## 📂 Project Structure

PitchSense_AI/
│
├── dataset/
├── app.py
├── detect.py
├── track_objects.py
├── ball_speed.py
├── speed_calculator.py
├── decision_analysis.py
├── requirements.txt
├── README.md
└── .gitignore


## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/PitchSense-AI.git

### Move into the Project Folder

```bash
cd PitchSense-AI

### Create a Virtual Environment

```bash
python -m venv venv

### Activate the Virtual Environment

Windows

```bash
venv\Scripts\activate

### Install Dependencies

```bash
pip install -r requirements.txt



## ▶️ Run the Project

Execute the following files in order:

```bash
python app.py

```bash
python detect.py

```bash
python track_objects.py

```bash
python ball_speed.py

```bash
python speed_calculator.py

```bash
python decision_analysis.py


## 📈 Workflow

1. Load Cricket Video
2. Extract Frames
3. Detect Player, Bat and Ball
4. Track Object Positions
5. Calculate Ball Movement
6. Estimate Ball Speed
7. Perform Cricket Event Analysis
8. Generate Output


## 📸 Sample Output

- Frame Extraction
- Object Detection
- Ball Tracking
- Cricket Event Analysis

(Add screenshots here after uploading them.)


## 🚀 Future Enhancements

- Real-time cricket video analysis
- Ball landing detection
- Bat-ball impact detection
- Stump detection
- LBW prediction
- Shot classification
- Automatic highlight generation
- Single-click execution using `main.py`
- Interactive web dashboard


## 🤝 Contribution

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request


## 📄 License

This project is licensed under the MIT License.




