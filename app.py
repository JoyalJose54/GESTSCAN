from flask import Flask, render_template, Response, redirect, url_for
import cv2
import os
import mediapipe as mp
import numpy as np
from mediapipe.tasks.python.vision import HandLandmarker, HandLandmarkerOptions
from mediapipe.tasks.python.core import base_options

app = Flask(__name__)

# --- CONFIGURATION ---   
SWIPE_COOLDOWN = 15   
SMOOTHING_FACTOR = 0.15
PATIENTS_FOLDER = "patients"

# --- THE "DATABASE" (Add your patient details here) ---
patients_db = {
    "Albin Reji": {
        "name": "Albin Reji",
        "age": 45,
        "blood_type": "O+",
        "condition": "Glioblastoma (Brain Tumor)",
        "symptoms": "Severe headaches, blurred vision",
        "history": "No prior surgeries. Allergic to Penicillin.",
        "folder_id": "albin reji"  # Must match the folder name in 'patients/'
    },
    "Al Ameen": {
        "name": "Al Ameen",
        "age": 29,
        "blood_type": "A-",
        "condition": "Viral Pneumonia",
        "symptoms": "Shortness of breath, Coughing",
        "history": "Asthma patient since childhood.",
        "folder_id": "al ameen"
    },
    "Amith": {
        "name": "Amith",
        "age": 22,
        "blood_type": "A-",
        "condition": "Alzhiemers",
        "symptoms": "Memory loss",
        "history": "Heart Patient",
        "folder_id": "amith"
}
}

# Ensure patients folder exists
if not os.path.exists(PATIENTS_FOLDER):
    os.makedirs(PATIENTS_FOLDER)

# Global State
camera = cv2.VideoCapture(0)
current_patient_images = []
current_img_index = 0
current_zoom_level = 1.0
target_zoom = 1.0
cooldown = 0

# --- MEDIAPIPE SETUP (Same as before) ---
options = HandLandmarkerOptions(
    base_options=base_options.BaseOptions(model_asset_path="hand_landmarker.task"),
    num_hands=1
)
landmarker = HandLandmarker.create_from_options(options)

def get_dist(p1, p2):
    return ((p1.x - p2.x)**2 + (p1.y - p2.y)**2) ** 0.5

def generate_frames():
    global current_img_index, current_zoom_level, target_zoom, cooldown, current_patient_images
    
    while True:
        success, frame = camera.read()
        if not success: break
        
        frame = cv2.flip(frame, 1)
        h_cam, w_cam = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = landmarker.detect(mp_image)
        
        status_color = (0, 255, 0)
        gesture_text = "NEUTRAL"
        left_line_color = (100, 100, 100)
        right_line_color = (100, 100, 100)

        if result.hand_landmarks:
            hand = result.hand_landmarks[0]
            thumb, index = hand[4], hand[8]
            dist = get_dist(index, thumb)

            # Zoom Logic
            if dist > 0.15:
                gesture_text = "ZOOMING"
                status_color = (0, 255, 255)
                target_zoom = max(1.0, min(1.0 + (dist - 0.15) * 10.0, 5.0))
            else:
                target_zoom = 1.0
            
            current_zoom_level += (target_zoom - current_zoom_level) * SMOOTHING_FACTOR

            # Swipe Logic
            if dist < 0.07:
                if index.x < 0.2:
                    left_line_color = (0, 255, 255)
                    if cooldown == 0 and current_patient_images:
                        current_img_index = (current_img_index - 1) % len(current_patient_images)
                        cooldown = SWIPE_COOLDOWN
                elif index.x > 0.8:
                    right_line_color = (0, 255, 0)
                    if cooldown == 0 and current_patient_images:
                        current_img_index = (current_img_index + 1) % len(current_patient_images)
                        cooldown = SWIPE_COOLDOWN

            for lm in hand:
                cv2.circle(frame, (int(lm.x * w_cam), int(lm.y * h_cam)), 3, status_color, -1)
        else:
             current_zoom_level += (1.0 - current_zoom_level) * (SMOOTHING_FACTOR / 2)

        if cooldown > 0: cooldown -= 1

        # RENDER MRI
        if current_patient_images:
            current_img = current_patient_images[current_img_index]
            h_mri, w_mri = current_img.shape[:2]
            rw, rh = w_mri / (2 * current_zoom_level), h_mri / (2 * current_zoom_level)
            cx, cy = w_mri // 2, h_mri // 2
            x1, y1 = max(0, int(cx - rw)), max(0, int(cy - rh))
            x2, y2 = min(w_mri, int(cx + rw)), min(h_mri, int(cy + rh))
            mri_final = cv2.resize(current_img[y1:y2, x1:x2], (1280, 720))
        else:
            mri_final = np.zeros((720, 1280, 3), dtype=np.uint8)
            cv2.putText(mri_final, "No Scans", (500, 360), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        # PIP
        pip_h, pip_w = 180, 240
        pip_cam = cv2.resize(frame, (pip_w, pip_h))
        cv2.line(pip_cam, (int(pip_w*0.2), 0), (int(pip_w*0.2), pip_h), left_line_color, 2)
        cv2.line(pip_cam, (int(pip_w*0.8), 0), (int(pip_w*0.8), pip_h), right_line_color, 2)
        cv2.rectangle(pip_cam, (0,0), (pip_w, pip_h), status_color, 2)
        mri_final[20:20+pip_h, 1280-pip_w-20:1280-20] = pip_cam

        cv2.putText(mri_final, f"ZOOM: {current_zoom_level:.1f}x", (30, 680), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.putText(mri_final, gesture_text, (1280-200, 680), cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)

        ret, buffer = cv2.imencode('.jpg', mri_final)
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

# --- UPDATED ROUTES ---

@app.route('/')
def dashboard():
    # Pass the database keys (patient IDs) to the template
    return render_template('dashboard.html', patients=patients_db)

@app.route('/profile/<patient_id>')
def profile(patient_id):
    # Fetch details from our "Database"
    patient = patients_db.get(patient_id)
    if not patient:
        return "Patient not found", 404
    return render_template('profile.html', p=patient, pid=patient_id)

@app.route('/view/<patient_id>')
def view_patient(patient_id):
    global current_patient_images, current_img_index
    
    patient = patients_db.get(patient_id)
    if not patient: return "Not found", 404
    
    # Load images from folder
    folder_name = patient['folder_id']
    p_path = os.path.join(PATIENTS_FOLDER, folder_name)
    current_patient_images = []
    
    if os.path.exists(p_path):
        for f in sorted(os.listdir(p_path)):
            if f.lower().endswith(('.jpg', '.png', '.jpeg')):
                img = cv2.imread(os.path.join(p_path, f))
                if img is not None: current_patient_images.append(img)
    
    current_img_index = 0
    return render_template('viewer.html', name=patient['name'])

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    # Only this computer can open the viewer. There is no login, so don't change the host to 0.0.0.0.
    app.run(host='127.0.0.1', port=5000, debug=False, threaded=True)
