import cv2
import os
import numpy as np

dataset = "dataset"

for file in os.listdir(dataset):
    path = os.path.join(dataset, file)

    print(f"\n🔍 Checking: {file}")

    image = cv2.imread(path)

    # ❌ Check if image loaded
    if image is None:
        print("❌ Image NOT loaded (corrupted or wrong path)")
        continue

    print(f"Original Shape: {image.shape}")
    print(f"Original Dtype: {image.dtype}")

    # ✅ Check dtype (8-bit)
    if image.dtype == np.uint8:
        print("✅ Correct: 8-bit image")
    else:
        print("❌ Wrong dtype → fixing...")
        image = image.astype("uint8")

    # ✅ Check channels
    if len(image.shape) == 2:
        print("⚠ Grayscale image → converting to RGB")
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    elif image.shape[2] == 4:
        print("⚠ RGBA image → converting to RGB")
        image = cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)

    elif image.shape[2] == 3:
        print("✅ Correct: 3 channels")

    # ✅ Convert to RGB (FINAL STEP)
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    print(f"Final Shape: {rgb.shape}")
    print(f"Final Dtype: {rgb.dtype}")

    # 🎯 Final validation
    if rgb.dtype == np.uint8 and len(rgb.shape) == 3 and rgb.shape[2] == 3:
        print("🎯 VALID IMAGE for face_recognition ✅")
    else:
        print("❌ STILL INVALID ❌")
