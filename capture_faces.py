import cv2
import os
import time

dataset_path = "dataset"
os.makedirs(dataset_path, exist_ok=True)

name = input("Enter name: ")

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

count = 0
last_capture_time = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("❌ Camera error")
        break

    frame = cv2.resize(frame, (640, 480))

    # ✅ Correct: grayscale for detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(80, 80)
    )

    for (x, y, w, h) in faces:
        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        current_time = time.time()

        # ⏱ Capture only every 1 second (avoid duplicates)
        if current_time - last_capture_time > 1 and count < 10:
            face = frame[y:y+h, x:x+w]

            file_path = os.path.join(dataset_path, f"{name}_{count}.jpg")
            cv2.imwrite(file_path, face)

            print(f"✅ Saved: {file_path}")

            count += 1
            last_capture_time = current_time

    cv2.imshow("Capture Faces", frame)

    # Stop when enough images collected
    if count >= 10:
        print("🎯 Done capturing images")
        break

    if cv2.waitKey(1) == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()