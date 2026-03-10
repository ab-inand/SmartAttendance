# 📸 Smart Attendance System with Face Detection
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)](https://opencv.org/)
[![Platform](https://img.shields.io/badge/Platform-Mac%20M1%20|%20Windows%20|%20Linux-lightgrey.svg)]()

A modern, high-performance attendance tracking system that uses **Computer Vision** to identify students and **SMTP** to notify administrators in real-time. Optimized specifically for **Apple Silicon (M1/M2/M3)** architecture.

---

## 🚀 Key Features
* **Real-Time Detection:** High-FPS face tracking using OpenCV.
* **Privacy-First:** Original training images are converted into 128-d embeddings. Raw images can be deleted after encoding.
* **Automated Logging:** Saves attendance with precise timestamps in `attendance.csv`.
* **Email Integration:** Sends instant alerts to teachers/admins upon successful recognition.
* **Hardware Optimized:** Uses frame downsampling to ensure smooth performance on low-resource devices.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Vision:** OpenCV, Face_Recognition (Dlib)
* **Data:** Pandas, Pickle
* **Communication:** SMTP (SSL/TLS)

---

## 📂 Project Structure
```text
├── training_images/     # (Deleted for Privacy) Add your .jpg photos here
├── main.py              # The core Real-Time Engine
├── enroll.py            # Data pipeline (converts images to math)
├── notifications.py     # Email Alert module
├── trained_faces.pkl    # Serialized "Face DNA" (Ready for Demo)
├── attendance.csv       # The generated log file
└── requirements.txt     # Dependency list
📥 How to Reuse This Project
If you want to use this system for your own classroom or office, follow these steps:

1. Setup Environment

Bash
git clone [https://github.com/YOUR_USERNAME/Smart-Attendance-System.git](https://github.com/YOUR_USERNAME/Smart-Attendance-System.git)
cd Smart-Attendance-System
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
2. Configuration (The changes you need to make)

To make the email system work for you, update notifications.py:

SENDER_EMAIL: Your Gmail address.

SENDER_PASSWORD: Your Google App Password.

RECEIVER_EMAIL: The email where you want to receive alerts.

3. Add Your Students

Place images of students in the training_images/ folder.

Name the files as Student_Name.jpg.

Run the encoder:

Bash
python enroll.py
4. Run the System

Bash
python main.py
🔒 Privacy & Security
This repository does not contain raw images of students. All identification is performed using numerical embeddings stored in trained_faces.pkl. To reuse this for a demo, simply look at the camera; if your name was encoded, the system will recognize you instantly.
