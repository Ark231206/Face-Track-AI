
import cv2
import os
import sqlite3
from datetime import datetime
from deepface import DeepFace

# Database connection
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(BASE_DIR, "attendance.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT,
    student_name TEXT,
    date TEXT,
    time TEXT,
    UNIQUE(student_id, date)
)
""")
conn.commit()

# Face dataset
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(BASE_DIR, "face_dataset")

if not os.path.exists(dataset_path):
    print("Face dataset not found!")
    conn.close()
    exit()

# Webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not detected!")
    conn.close()
    exit()

print("Face Track AI Attendance Started!")
print("Press Q to exit.")

frame_count = 0
status = "Looking for face..."
last_name = ""

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    # Recognize every 15 frames
    if frame_count % 15 == 0:
        try:
            results = DeepFace.find(
                img_path=frame,
                db_path=dataset_path,
                model_name="Facenet",
                detector_backend="opencv",
                enforce_detection=False,
                silent=True
            )

            status = "Unknown"

            if len(results) > 0 and not results[0].empty:
                identity = results[0].iloc[0]["identity"]

                folder_name = os.path.basename(
                    os.path.dirname(identity)
                )

                if "_" in folder_name:
                    student_id, student_name = folder_name.split("_", 1)

                    now = datetime.now()
                    date = now.strftime("%Y-%m-%d")
                    time = now.strftime("%H:%M:%S")

                    cursor.execute("""
                    INSERT OR IGNORE INTO attendance
                    (student_id, student_name, date, time)
                    VALUES (?, ?, ?, ?)
                    """, (student_id, student_name, date, time))

                    conn.commit()

                    last_name = student_name
                    status = "Recognized: " + student_name

                    if cursor.rowcount == 1:
                        print("Attendance marked:", student_name)
                    else:
                        print("Already marked today:", student_name)

        except Exception as e:
            print("Recognition error:", e)
            status = "Recognition error"

    cv2.putText(
        frame, status, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7, (0, 255, 0), 2
    )

    cv2.imshow("Face Track AI - Attendance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
conn.close()
cv2.destroyAllWindows()

print("Attendance system stopped.")
