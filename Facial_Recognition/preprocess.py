from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt
DATASET_DIR = Path("dataset")
processed_images = []
labels = []
IMAGE_SIZE = (64, 64)
for person_folder in sorted(DATASET_DIR.iterdir()):
    if not person_folder.is_dir():
        continue
    for image_file in sorted(person_folder.glob("*jpg")):
        image = cv2.imread(
            str(image_file),
            cv2.IMREAD_GRAYSCALE
        )
        if image is None:
            print("Could not load:", image_file)
            continue
        resize_image = cv2.resize(
            image,
            IMAGE_SIZE
        )
        normalized_images = resize_image/ 255.0
        processed_images.append(normalized_images)
        labels.append(person_folder.name)
x = np.array(processed_images)
y = np.array(labels)
print("IMAGE PROCESSING COMPLETED")
print("--------------------------")
print("Total processed images:", len(x))
print("Image dimension:", x.shape)
print("Number of identities:", len(np.unique(y)))
plt.figure(figsize=(10, 4))
for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.imshow(x[i], cmap="gray")
    plt.title(y[i])
    plt.axis("off")
plt.tight_layout()
plt.show()