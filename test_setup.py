import cv2
import face_recognition
import platform

print(f"Running on: {platform.machine()}") # Should say arm64
print(f"OpenCV Version: {cv2.__version__}")

# Test Camera Access
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Cannot access camera. Check Privacy settings.")
else:
    print("Success: Camera is ready.")
    cap.release()
