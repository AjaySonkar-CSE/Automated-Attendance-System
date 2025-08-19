import cv2
import datetime
from db import connect_db

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer/trainer.yml")
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

conn = connect_db()
cursor = conn.cursor()

# Open camera
cam = cv2.VideoCapture(0)

while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, 1.2, 5)

    for (x,y,w,h) in faces:
        emp_id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 50:  # Recognized
            cursor.execute("SELECT name FROM employees WHERE emp_id=%s", (emp_id,))
            name = cursor.fetchone()[0]

            cv2.putText(img, name, (x+5,y-5), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            now = datetime.datetime.now()
            cursor.execute("INSERT INTO attendance (emp_id, date, time) VALUES (%s,%s,%s)",
                           (emp_id, now.date(), now.time()))
            conn.commit()
        else:
            cv2.putText(img, "Unknown", (x+5,y-5), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

        cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

    cv2.imshow("Attendance System", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
conn.close()
