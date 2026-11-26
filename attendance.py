import os
import sqlite3
from datetime import datetime

# Connect to database
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(BASE_DIR, "attendance.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create attendance table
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

def mark_attendance(student_id, student_name):
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    try:
        cursor.execute("""
        INSERT INTO attendance
        (student_id, student_name, date, time)
        VALUES (?, ?, ?, ?)
        """, (student_id, student_name, date, time))

        conn.commit()
        print("Attendance marked successfully!")

    except sqlite3.IntegrityError:
        print("Attendance already marked today!")

# Test attendance
student_id = input("Enter Student ID: ")
student_name = input("Enter Student Name: ")

mark_attendance(student_id, student_name)

conn.close()
