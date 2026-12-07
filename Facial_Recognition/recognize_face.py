import cv2
import numpy as np
import joblib
import sys
model = joblib.load("face_recognition_model.pkl")
def recognize_face(image_path):
    image = cv2.imread(
        image_path,
        cv2.IMREAD_GRAYSCALE
    )
    if image is None:
        print("Could not load image:", image_path)
        return
    image = cv2.resize(image, (64, 64))
    image = image/ 255.0
    image = image.flatten()
    image = image.reshape(1, -1)
    prediction = model.predict(image)
    print("---------------------")
    print("FACIAL RECOGNITION RESULT")
    print("----------------------")
    print("Recognized person:", prediction[0])
if len(sys.argv) < 2:
    print("Usage: python recognize_face.py image.jpg")
else:
    recognize_face(sys.argv[1])
