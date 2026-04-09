import cv2   

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # this will load pretrained haarcascade model
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)  #this detect the face 

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)   #Draws a rectangle around the face 

    cv2.imshow("Face Detection", frame)   #shows the output window and its name 

  #pressing esc to exit the Window
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()