import joblib
from pathlib import Path
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report
DATASET_DIR = Path("dataset")
X = []
Y = []
for person_folder in sorted(DATASET_DIR.iterdir()):
    if not person_folder.is_dir():
        continue
    for image_file in sorted(person_folder.glob("*.jpg")):
        image = cv2.imread(
            str(image_file),
            cv2.IMREAD_GRAYSCALE
        )
        if image is None:
            continue
        image = cv2.resize(image,(64,64))
        image = image/ 255.0
        image = image.flatten()
        X.append(image)
        Y.append(person_folder.name)
X = np.array(X)
Y = np.array(Y)
print("Total images:", len(X))
print("Total identitities:", len(np.unique(Y)))
print("Features per image:", X.shape[1])
X_train, X_test, Y_train, Y_test = train_test_split(
    X,
    Y,
    test_size=0.30,
    random_state=42,
    stratify=Y
)
print("Training images:", len(X_train))
print("Testing images:", len(X_test))
model = make_pipeline(
    StandardScaler(),
    SVC(kernel="linear", C=1.0)
)
print("\nTraining the facial recognition model...")
model.fit(X_train, Y_train)
print("Model training completed")
joblib.dump(model, "face_recognition_model.pkl")
print("Model saved successfully!")
predictions = model.predict(X_test)
accuracy = accuracy_score(Y_test, predictions)
print("\nFACIAL RECOGNITION RESULTS")
print("----------------------------")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(
    classification_report(
        Y_test,
        predictions,
        zero_division=0
    )
)
joblib.dump(model, "face_recognition_model.pkl")
print("Model saved successfully!")

