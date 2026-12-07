from pathlib import Path
import cv2
from sklearn.datasets import fetch_olivetti_faces
OUTPUT_DIR = Path("dataset")
print("Downloading facial image dataset...")
faces = fetch_olivetti_faces(
    data_home="data/source", 
    shuffle=False
)
print("Dataset downloaded sucessfully!")
number_of_people = 20
images_per_person = 10
save_count = 0
for person_id in range(number_of_people):
    person_folder = OUTPUT_DIR/ f"person_{person_id + 1:02d}"
    person_folder.mkdir(parents=True, exist_ok=True)
    for image_number in range(images_per_person):
        index = person_id * images_per_person + image_number
        face = faces.images[index]
        face= (face* 255).round().astype("uint8")
        filename = f"image_{image_number + 1:02d}.jpg"
        image_path = person_folder/ filename
        cv2.imwrite(str(image_path), face)
        save_count += 1
print("----------------------------")
print("FACIAL DATASET CREATED")
print("----------------------------")
print("Number of people:", number_of_people)
print("images per prson:", images_per_person)
print("Total images saved:", save_count)
print("Dataset location:", OUTPUT_DIR)
