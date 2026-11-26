
import cv2
import os

# Load face detection model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

cascade_path = os.path.join(
    BASE_DIR,
    "haarcascade_frontalface_default.xml"
)

face_cascade = cv2.CascadeClassifier(cascade_path)

if face_cascade.empty():
    print("Face model not loaded!")
    exit()

# Get student details
student_id = input("Enter Student ID: ")
student_name = input("Enter Student Name: ")

# Create student folder
dataset_path = os.path.join(BASE_DIR, "face_dataset")

folder = os.path.join(
    dataset_path,
    student_id + "_" + student_name.replace(" ", "_")
)
os.makedirs(folder, exist_ok=True)

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not detected!")
    exit()

count = 0
print("Press C to capture a face image. Press Q to exit.")

while count < 20:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, 1.1, 5, minSize=(80, 80)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv2.putText(
        frame, f"Images: {count}/20 - Press C",
        (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
        0.7, (0, 255, 0), 2
    )

    cv2.imshow("Student Face Registration", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c') and len(faces) > 0:
        x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (200, 200))

        count += 1
        filename = os.path.join(folder, f"{count}.jpg")
        cv2.imwrite(filename, face)
        print(f"Saved image {count}/20")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("Registration completed. Images saved:", count)
