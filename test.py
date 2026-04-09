import face_recognition
import cv2

img = cv2.imread("dataset/Prince_0.jpg")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

print(type(rgb))
print(rgb.dtype)
print(rgb.shape)

face_locations = face_recognition.face_locations(rgb)

print(face_locations)