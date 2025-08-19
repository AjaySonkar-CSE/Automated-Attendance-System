import cv2
import os
from db import connect_db

# Connect to DB
conn = connect_db()
cursor = conn.cursor()

# Enter employee name
emp_name = input("Enter employee name: ")

# Insert employee into DB
cursor.execute("INSERT INTO employees (name) VALUES (%s)", (emp_name,))
emp_id = cursor.lastrowid  # Auto-generated employee ID
conn.commit()

# Dataset folder
dataset_dir = "dataset"
if not os.path.exists(dataset_dir):
    os.makedirs(dataset_dir)

# Open camera
cam = cv2.VideoCapture(0)
detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

print("Capturing face images... Look at the camera!")

count = 0
while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        cv2.imwrite(f"dataset/User.{emp_id}.{count}.jpg", gray[y:y+h, x:x+w])
        cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

    cv2.imshow("Face Capture", img)

    if cv2.waitKey(1) & 0xFF == ord('q') or count >= 50:
        break

cam.release()
cv2.destroyAllWindows()
print("Face dataset collection complete!")
