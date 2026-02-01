# GESTSCAN

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0%2B-000000?style=for-the-badge&logo=flask&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Gesture%20Recognition-00BFFF?style=for-the-badge&logo=mediapipe&logoColor=white)

> **Touchless Medical Image Navigation System**  
> Navigate MRI and CT scans in sterile environments using intuitive hand gestures.

---

## 🏥 Overview

**GESTSCAN** is a gesture-based medical imaging system designed for surgeons and medical professionals. In operating rooms, maintaining sterility is paramount. Touching keyboards or screens can lead to cross-contamination.

GESTSCAN solves this by enabling **touchless interaction** with medical images. Using a standard webcam and advanced computer vision, doctors can browse, zoom, and inspect MRI/CT scans using simple hand gestures, ensuring a safe and sterile environment.

---

## ✨ Key Features

- **👋 Touchless Navigation:** seamless image switching (Next/Previous) using hand swipes.
- **🔍 Dynamic Zoom:** Intuitive pinch-to-zoom gesture for detailed inspection of scans.
- **🖥️ Patient Dashboard:** Centralized view of patient profiles, medical history, and scan directories.
- **⚡ Real-time Feedback:** Low-latency visual indicators and Picture-in-Picture (PiP) view.
- **🏥 Sterile-Ready:** Reduces risk of cross-infection during procedures.

---

## 🖼️ Gallery & Demo

### Screenshots
Screenshots of the application and gesture detection are available in the [`images/`](images/) folder.

### Demo Video
A working demonstration of the project can be found in the [`video/`](video/) folder:  
🎥 **[Watch Demo Video](video/GESTSCAN%20WORKING(1).mp4)**

---

## 🛠️ Tech Stack

- **Backend Framework:** [Flask](https://flask.palletsprojects.com/)
- **Computer Vision:** [OpenCV](https://opencv.org/) & [MediaPipe](https://developers.google.com/mediapipe)
- **Frontend:** HTML5, CSS3 (Jinja2 Templates)
- **Language:** Python 3.x

---

## 🚀 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/JoyalJose54/GESTSCAN.git
   cd GESTSCAN
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install flask opencv-python mediapipe numpy
   ```

4. **Prepare Assets**
   - Ensure `hand_landmarker.task` is in the root directory.
   - Add patient images to the `patients/` folder.

5. **Run the Application**
   ```bash
   python app.py
   ```
   Access the dashboard at `http://127.0.0.1:5000`.

---

## 🎮 Usage Guide / Gestures

Ensure your hand is visible in the camera frame.

| Action | Gesture | Visual Feedback |
| :--- | :--- | :--- |
| **Next Image** | Move index finger to **Right Edge** | Green Line Indicator |
| **Previous Image** | Move index finger to **Left Edge** | Yellow Line Indicator |
| **Zoom In** | **Pinch** Thumb & Index Finger apart | Status: **ZOOMING** (Cyan) |
| **Reset Zoom** | Release pinch | Status: **NEUTRAL** |

> **Note:** This project is not hosted online and is designed to run locally for security and performance.

---

## �‍👩‍👧 Team Details

- **Joyal Jose J** – Backend Development & Gesture Recognition
- **Aswin S** – Frontend Development
- **Abhinav C** – Documentation & Testing

---

## � Project Structure

```
GESTSCAN/
├── app.py                # Main Application Logic
├── hand_landmarker.task  # MediaPipe Model
├── patients/             # Patient Image Database
├── templates/            # HTML Views
├── images/               # Project Screenshots
├── video/                # Demo Videos
└── README.md             # Documentation
```

---

*Developed for the TOC H HACKATHON.*
