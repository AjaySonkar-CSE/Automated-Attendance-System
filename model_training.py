import cv2
import numpy as np
from PIL import Image
import os

dataset_dir = "dataset"
trainer_dir = "trainer"
if not os.path.exists(trainer_dir):
    os.makedirs(trainer_dir)

recognizer = cv2.face.LBPHFaceRecognizer_create()
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def get_images_and_labels(path):
    image_paths = [os.path.join(path, f) for f in os.listdir(path)]
    face_samples, ids = [], []

    for image_path in image_paths:
        img = Image.open(image_path).convert('L')  # grayscale
        img_np = np.array(img, 'uint8')
        emp_id = int(os.path.split(image_path)[-1].split(".")[1])

        faces = detector.detectMultiScale(img_np)
        for (x, y, w, h) in faces:
            face_samples.append(img_np[y:y+h, x:x+w])
            ids.append(emp_id)
    return face_samples, ids

faces, ids = get_images_and_labels(dataset_dir)
recognizer.train(faces, np.array(ids))
recognizer.save(f"{trainer_dir}/trainer.yml")

print("Training complete! Model saved.")
