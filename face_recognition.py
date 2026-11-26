
import cv2
import os
from deepface import DeepFace

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not detected!")
    exit()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

dataset_path = os.path.join(BASE_DIR, "face_dataset")

if not os.path.exists(dataset_path):
    print("Face dataset folder not found!")
    exit()

print("Face Recognition Started. Press Q to exit.")

frame_count = 0
recognized_name = "Checking..."

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    # Run recognition every 15 frames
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

            recognized_name = "Unknown"

            if len(results) > 0 and not results[0].empty:
                identity = results[0].iloc[0]["identity"]
                folder_name = os.path.basename(
                    os.path.dirname(identity)
                )
                recognized_name = folder_name

        except Exception as e:
            print("Recognition error:", e)
            recognized_name = "Unknown"

    # Display result
    cv2.putText(
        frame,
        recognized_name,
        (30, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Face Recognition - Face Track AI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("Face Recognition Stopped.")
