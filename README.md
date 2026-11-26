# Face Track AI – AI Powered Face Recognition Attendance System

Face Track AI is a Python-based attendance management system that uses face recognition technology to identify registered students and automatically record their attendance.

The project uses computer vision and deep learning to make attendance recording easier and reduce manual work.

## Features

- Face detection through webcam
- Student face registration
- Face recognition using DeepFace
- Automatic attendance recording
- Attendance management using SQLite
- Web-based attendance dashboard using Flask
- Attendance records export to CSV

## Technologies Used

- Python
- OpenCV
- DeepFace
- NumPy
- Flask
- SQLite
- Haar Cascade Classifier

## Project Structure

```text
Face-Track-AI/
│
├── app.py
├── attendance.py
├── face_attendance.py
├── face_detection.py
├── face_recognition.py
├── face_registration.py
├── webcam_test.py
├── haarcascade_frontalface_default.xml
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ark231206/Face-Track-AI.git
```

### 2. Open the project folder

```bash
cd Face-Track-AI
```

### 3. Create a virtual environment

```bash
python -m venv facetrack_env
```

### 4. Activate the environment (Windows)

```bash
facetrack_env\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run

Run the relevant Python files for student registration and face recognition.

To start the Flask dashboard:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

A webcam is required for face registration and recognition.

## Database

SQLite is used to store attendance records. The face dataset is created locally during student registration and is not included in this public repository.

## Future Improvements

- Improve face recognition accuracy
- Add administrator login
- Generate attendance reports
- Improve dashboard design

## Author

**Ayush Kumar**

BCA Student

Medi-Caps University, Indore

---

*Developed as an academic minor project.*
