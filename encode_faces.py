# import face_recognition
# import cv2
# import os
# import pickle
# import numpy as np

# dataset = "dataset"

# known_encodings = []
# known_names = []
# # id = range(1,1000)
# for file in os.listdir(dataset):
#     path = os.path.join(dataset, file)

#     image = cv2.imread(path)

#     # If image not loaded
#     if image is None:
#         print(f"Cannot read: {file}")
#         continue

#     # Ensure correct type
#     image = np.array(image, dtype=np.uint8)

#     # Resize (important)
#     image = cv2.resize(image, (500, 500))

#     #  Convert to RGB (REQUIRED)
#     rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

#     #  DEBUG (VERY IMPORTANT)
#     print(f"{file} → shape: {rgb.shape}, dtype: {rgb.dtype}")

#     try:
#         face_locations = face_recognition.face_locations(rgb,model="cnn")
#     except Exception as e:
#         print(f"Face detection error in {file}: {e}")
#         continue

#     if len(face_locations) == 0:
#         print(f"No face found: {file}")
#         continue

#     encodings = face_recognition.face_encodings(rgb, face_locations)

#     if len(encodings) == 0:
#         print(f"Encoding failed: {file}")
#         continue

#     name = file.split("_")[0]

#     for encoding in encodings:
#         known_encodings.append(encoding)
#         known_names.append(name)

#     print(f" Processed: {file}")

# # Save encodings
# data = {"encodings": known_encodings, "names": known_names}

# with open(f"encodings.pkl", "wb") as f:
#     pickle.dump(data, f)

# print("Encoding complete!")






import face_recognition
import cv2
import os
import pickle
import numpy as np

dataset = "dataset"

# Load old data
if os.path.exists("encodings.pkl"):
    with open("encodings.pkl", "rb") as f:
        data = pickle.load(f)
        known_encodings = data["encodings"]
        known_names = data["names"]
    print("✅ Loaded old encodings")
else:
    known_encodings = []
    known_names = []
    print("🆕 Creating new encoding file")

# Count existing encodings per person
name_count = {}
for name in known_names:
    name_count[name] = name_count.get(name, 0) + 1

MAX_PER_PERSON = 50   # important limit

for file in os.listdir(dataset):
    path = os.path.join(dataset, file)

    if not file.lower().endswith((".jpg", ".png", ".jpeg")):
        continue

    image = cv2.imread(path)

    if image is None:
        print(f" Cannot read: {file}")
        continue

    image = cv2.resize(image, (300, 300))
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    try:
        face_locations = face_recognition.face_locations(rgb, model="cnn")
    except Exception as e:
        print(f" Error in {file}: {e}")
        continue

    if len(face_locations) == 0:
        print(f" No face: {file}")
        continue

    encodings = face_recognition.face_encodings(rgb, face_locations)

    name = file.split("_")[0]

    # Limit encodings per person
    if name_count.get(name, 0) >= MAX_PER_PERSON:
        print(f" Limit reached for {name}, skipping {file}")
        continue

    for encoding in encodings:
        known_encodings.append(encoding)
        known_names.append(name)

        name_count[name] = name_count.get(name, 0) + 1

    print(f"✅ Added: {file}")

#  Save combined data
data = {
    "encodings": known_encodings,
    "names": known_names
}

with open("encodings.pkl", "wb") as f:
    pickle.dump(data, f)

print("🎯 Updated: old + new data combined")