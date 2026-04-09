import face_recognition
import cv2
import pickle
import sqlite3
from datetime import datetime

# Load encodings
with open("encodings.pkl", "rb") as f:
    data = pickle.load(f)

# Camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Window
cv2.namedWindow("Visitor System", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Visitor System", 900, 700)

# DB
conn = sqlite3.connect("visitors.db")
cursor = conn.cursor()

last_seen = {}
frame_count = 0

# 🔥 NEW: store previous detections (for smooth display)
prev_boxes = []
prev_names = []

def update_visit(name):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("SELECT * FROM visitors WHERE name=?", (name,))
    result = cursor.fetchone()

    if result is None:
        cursor.execute("""
        INSERT INTO visitors (name, first_visit, last_visit, visit_count)
        VALUES (?, ?, ?, ?)
        """, (name, now, now, 1))
    else:
        cursor.execute("""
        UPDATE visitors
        SET last_visit=?, visit_count=visit_count+1
        WHERE name=?
        """, (now, name))

    cursor.execute("""
    INSERT INTO visits (name, timestamp)
    VALUES (?, ?)
    """, (name, now))

    conn.commit()


while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Camera failed")
        break

    frame_count += 1

    original_frame = frame.copy()

    # Resize for processing
    small_frame = cv2.resize(frame, (320, 240))
    rgb = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    # 🔥 Detect only every 2nd frame
    if frame_count % 2 == 0:
        boxes = face_recognition.face_locations(rgb, model="hog")
        encodings = face_recognition.face_encodings(rgb, boxes)

        prev_boxes = []
        prev_names = []

        for encoding, box in zip(encodings, boxes):

            distances = face_recognition.face_distance(data["encodings"], encoding)

            name = "Unknown"

            if len(distances) > 0:
                best_match = distances.argmin()

                if distances[best_match] < 0.45:
                    name = data["names"][best_match]

                    current_time = datetime.now()

                    if name not in last_seen or (current_time - last_seen[name]).seconds > 10:
                        print(f"Visitor: {name}")
                        update_visit(name)
                        last_seen[name] = current_time

            prev_boxes.append(box)
            prev_names.append(name)

    # 🔥 ALWAYS DRAW (this removes flicker)
    for box, name in zip(prev_boxes, prev_names):

        (top, right, bottom, left) = box

        # Scale back
        top *= 2
        right *= 2
        bottom *= 2
        left *= 2

        # Color logic
        color = (255, 0, 0) if name != "Unknown" else (0, 0, 255)

        # Draw box
        cv2.rectangle(original_frame, (left, top), (right, bottom), color, 3)

        # 🔥 Label background (looks pro)
        cv2.rectangle(original_frame, (left, top-30), (right, top), color, -1)

        # Text
        cv2.putText(original_frame, name, (left+5, top-8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    # Show
    cv2.imshow("Visitor System", original_frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
conn.close()
cv2.destroyAllWindows()
