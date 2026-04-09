import cv2

cap = cv2.VideoCapture(0)  # captue the video from camera by uisng open cv 

while True:
    ret, frame = cap.read()
    cv2.imshow("Camera Test", frame)
    #preseeing esc will exit the camera
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()