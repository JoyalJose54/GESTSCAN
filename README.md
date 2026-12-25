# GESTSCAN

![Python](https://img.shields.io/badge/Python-3-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20app-000000?style=for-the-badge&logo=flask&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Landmarker-00BFFF?style=for-the-badge&logo=mediapipe&logoColor=white)

**Browse and zoom medical scans with hand gestures, using only a webcam.**

🏆 First Prize, GENHACK 1.0 (Toc H, January 2026)

## Overview

In an operating room, touching a keyboard or mouse can break sterility. GESTSCAN lets a surgeon move through MRI and CT images and zoom into them without touching anything. MediaPipe tracks the hand from a normal webcam, and the app turns finger positions into commands.

It is a hackathon prototype, not a certified medical device.

## Features

- **Next and previous image** by pinching and moving the hand to the edge of the frame. The list wraps around at both ends.
- **Smooth zoom up to 5x**, controlled by the distance between thumb and index finger. The view eases back to 1x when you let go.
- **Accidental-swipe protection:** a 15-frame pause after each image change.
- **Patient dashboard** with a profile page (details and history) for each patient.
- **Scan viewer** that streams a 1280x720 picture with the camera feed shown in a corner.
- **On-screen feedback:** edge lines and a status label show which gesture was recognised.
- **"No Scans" message** when a patient has no image folder.

## Gestures

| Action | Gesture | Feedback |
| :--- | :--- | :--- |
| Next image | Pinch, then move the index finger to the right edge | Line on the right |
| Previous image | Pinch, then move the index finger to the left edge | Line on the left |
| Zoom in | Spread thumb and index finger apart | Status shows zooming |
| Reset zoom | Bring the fingers back together | Status shows neutral |

Keep your hand inside the camera frame and use even lighting.

## How it works

```mermaid
flowchart LR
    Cam[Webcam] --> CV[OpenCV frame] --> MP[MediaPipe Hand Landmarker]
    MP --> G[Gesture logic: pinch, edge, spread]
    G --> V[Scan with zoom and camera inset]
    V --> S[MJPEG stream from Flask] --> B[Browser]
```

| Route | Purpose |
| :--- | :--- |
| `/` | Patient dashboard |
| `/profile/<id>` | Patient profile |
| `/view/<id>` | Scan viewer |
| `/video_feed` | Live video stream used by the viewer |

## Demo

- Screenshots: [`images/`](images/)
- Video: [watch the demo](video/GESTSCAN%20WORKING%20%281%29.mp4)
- Presentation: [Gestscan.pdf](Gestscan.pdf)

## Run it

You need Python 3 and a webcam.

```bash
git clone https://github.com/JoyalJose54/GESTSCAN.git
cd GESTSCAN
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install flask opencv-python mediapipe numpy
python app.py
```

Open `http://127.0.0.1:5000`. Keep `hand_landmarker.task` next to `app.py`.

To add scans, put images in `patients/<name>/` and add the patient to the dictionary in `app.py`.

## Limitations

- Patients are defined in `app.py`; there is no database.
- Works for one hand and one viewer at a time, because the zoom and image position are shared.
- There is no login, and the server runs in Flask debug mode on all network interfaces. Run it only on a trusted computer and network, and never with real patient data.

## Project structure

```
GESTSCAN/
├── app.py                # Flask app and gesture logic
├── hand_landmarker.task  # MediaPipe hand model
├── patients/             # Scan images, one folder per patient
├── templates/            # Dashboard, profile and viewer pages
├── images/               # Screenshots
├── video/                # Demo video
└── project/              # Earlier copy of the app
```

## Team

- **Joyal Jose J**: backend and gesture recognition
- **Aswin S**: frontend
- **Abhinav C**: documentation and testing
