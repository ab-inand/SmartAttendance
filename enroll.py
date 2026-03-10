import face_recognition
import os
import pickle

def encode_faces():
    encoded_data = {}
    path = "training_images"
    
    if not os.path.exists(path) or not os.listdir(path):
        print("Error: No images found in 'training_images' folder.")
        return

    for file in os.listdir(path):
        if file.endswith((".jpg", ".png", ".jpeg")):
            name = os.path.splitext(file)[0]
            print(f"Processing {name}...")
            
            img = face_recognition.load_image_file(f"{path}/{file}")
            encodings = face_recognition.face_encodings(img)
            
            if len(encodings) > 0:
                encoded_data[name] = encodings[0]
                print(f"Success: {name} registered.")
            else:
                print(f"Skipping {file}: No face detected.")

    with open("trained_faces.pkl", "wb") as f:
        pickle.dump(encoded_data, f)
    print("\n--- Part 2 Complete: 'trained_faces.pkl' is ready! ---")

if __name__ == "__main__":
    encode_faces()
