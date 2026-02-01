# GESTSCAN

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0%2B-000000?style=for-the-badge&logo=flask&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Gesture%20Recognition-00BFFF?style=for-the-badge&logo=mediapipe&logoColor=white)

> **Touchless Medical Image Navigation System**  
> Navigate MRI and CT scans in sterile environments using intuitive hand gestures.

---

## 🏥 Overview

**GESTSCAN** is a cutting-edge web application designed for medical professionals. In operating rooms and sterile environments, touching a screen or keyboard can lead to contamination. GESTSCAN solves this by allowing doctors to browse, view, and zoom into patient scans (MRI, CT, X-Ray) using *contactless hand gestures*.

Powered by **MediaPipe** for precise hand tracking and **Flask** for a robust backend, GESTSCAN transforms a standard webcam into a sterile input device.

---

## ✨ Key Features

- **👋 Touchless Navigation:** seamless image switching using simple hand swipes.
- **🔍 Dynamic Zoom:** Intuitive pinch-to-zoom gesture for detailed inspection of scans.
- **🖥️ Patient Dashboard:** Centralized view of patient profiles, medical history, and scan directories.
- **⚡ Real-time Feedback:** Low-latency visual indicators and Picture-in-Picture (PiP) camera view to guide user gestures.
- **🏥 Sterile-Ready:** Designed specifically to eliminate physical contact with hardware during medical procedures.

---

## 🛠️ Tech Stack

- **Backend Framework:** [Flask](https://flask.palletsprojects.com/)
- **Computer Vision:** [OpenCV](https://opencv.org/) & [MediaPipe](https://developers.google.com/mediapipe)
- **Frontend:** HTML5, CSS3, Jinja2 Templates
- **Language:** Python 3.x

---

## 🚀 Installation & Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/YourUsername/GESTSCAN.git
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
   - Ensure the `hand_landmarker.task` file is in the root directory (required for MediaPipe).
   - Add patient images to the `patients/` folder (organized by folder name).

5. **Run the Application**
   ```bash
   python app.py
   ```
   Access the dashboard at `http://127.0.0.1:5000`.

---

## 🎮 Usage Guide / Gestures

GESTSCAN uses your webcam to track your hand landmarks. Ensure your hand is visible in the camera frame.

| Action | Gesture | Visual Feedback |
| :--- | :--- | :--- |
| **Next Image** | Move index finger to the **Right Edge** (screen right) | Green Line Indicator |
| **Previous Image** | Move index finger to the **Left Edge** (screen left) | Yellow Line Indicator |
| **Zoom In** | **Pinch** Thumb & Index Finger apart | Status: **ZOOMING** (Cyan) |
| **Reset Zoom** | Release pinch or bring fingers close | Status: **NEUTRAL** |

> **Note:** A cool-down period is implemented between swipes to prevent accidental double-swipes.

---

## 📂 Project Structure

```
GESTSCAN/
├── app.py                # Main Flask Application & Logic
├── hand_landmarker.task  # MediaPipe Model
├── patients/             # Database of Patient Images
│   ├── albin reji/       # Example Patient Folder
│   ├── al ameen/
│   └── amith/
├── templates/            # HTML Templates
│   ├── dashboard.html
│   ├── profile.html
│   └── viewer.html
└── README.md             # Project Documentation
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

*Developed for the RSET Project.*
