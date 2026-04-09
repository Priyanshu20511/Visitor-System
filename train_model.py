import cv2
import os
import numpy as np

dataset_path = "dataset"

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

faces = []
labels = []

label_map = {}
current_label = 0

for file in os.listdir(dataset_path):
    path = os.path.join(dataset_path, file)

    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    name = file.split("_")[0]

    if name not in label_map:
        label_map[name] = current_label
        current_label += 1

    label = label_map[name]

    detected_faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in detected_faces:
        face = gray[y:y+h, x:x+w]
        faces.append(face)
        labels.append(label)


model = cv2.face.LBPHFaceRecognizer_create()
model.train(faces, np.array(labels))

model.save("face_model.xml")

print("Model trained successfully!")
print("Label Map:", label_map)