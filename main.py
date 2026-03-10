import cv2
import face_recognition
import pickle
import pandas as pd
import os
import numpy as np
from datetime import datetime
from notifications import send_attendance_alert

# --- CONFIGURATION (Adjust these if needed) ---
TRAINED_DATA_FILE = "trained_faces.pkl"
ATTENDANCE_FILE = "attendance.csv"
TOLERANCE = 0.6  # Lower = Stricter, Higher = More lenient. Try 0.5 or 0.7 if needed.

# 1. Load the trained faces
if not os.path.exists(TRAINED_DATA_FILE):
    print(f"❌ Error: {TRAINED_DATA_FILE} not found. Run enroll.py first!")
    exit()

print("Loading Face Database...")
with open(TRAINED_DATA_FILE, "rb") as f:
    known_face_data = pickle.load(f)

known_face_encodings = list(known_face_data.values())
known_face_names = list(known_face_data.keys())

# 2. Initialize Camera
video_capture = cv2.VideoCapture(0)

def mark_attendance(name):
    now = datetime.now()
    date_string = now.strftime("%Y-%m-%d")
    time_string = now.strftime("%H:%M:%S")

    if not os.path.exists(ATTENDANCE_FILE):
        df = pd.DataFrame(columns=["Name", "Date", "Time"])
        df.to_csv(ATTENDANCE_FILE, index=False)

    df = pd.read_csv(ATTENDANCE_FILE)
    already_marked = ((df['Name'] == name) & (df['Date'] == date_string)).any()

    if not already_marked:
        new_entry = pd.DataFrame([[name, date_string, time_string]], columns=["Name", "Date", "Time"])
        df = pd.concat([df, new_entry], ignore_index=True)
        df.to_csv(ATTENDANCE_FILE, index=False)
        print(f"✅ Attendance recorded: {name}")

        send_attendance_alert(name)

print("\n--- SYSTEM ACTIVE (Press 'q' to quit) ---")

while True:
    ret, frame = video_capture.read()
    if not ret: break

    # Optimization for M1
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding, face_location in zip(face_encodings, face_locations):
        # Calculate how similar the face is to our database
        face_distances = face_recognition.face_distance(known_face_encodings, face_encoding)
        
        name = "Unknown"
        if len(face_distances) > 0:
            best_match_index = np.argmin(face_distances)
            distance = face_distances[best_match_index]
            
            # DEBUG: Print distance to terminal to help you calibrate
            print(f"Detected potential match: {known_face_names[best_match_index]} | Distance: {distance:.2f}")

            if distance < TOLERANCE:
                name = known_face_names[best_match_index]
                mark_attendance(name)

        # Draw UI
        top, right, bottom, left = [v * 4 for v in face_location]
        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.putText(frame, f"{name}", (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.75, color, 2)

    cv2.imshow('Smart Attendance - Debug Mode', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
cv2.waitKey(1)