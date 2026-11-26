
from flask import Flask, render_template_string, request, Response
import sqlite3
import os
import csv
import io
from datetime import datetime

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "attendance.db")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Face Track AI Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            margin: 0;
            padding: 30px;
            color: #1e293b;
        }
        h1 { margin-bottom: 5px; }
        .subtitle { color: #64748b; }
        .cards {
            display: flex;
            gap: 20px;
            margin: 25px 0;
            flex-wrap: wrap;
        }
        .card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            flex: 1;
            min-width: 170px;
            box-shadow: 0 2px 8px #0001;
        }
        .number {
            font-size: 30px;
            font-weight: bold;
            color: #2563eb;
        }
        input, button, .download {
            padding: 11px;
            border-radius: 6px;
            border: 1px solid #cbd5e1;
        }
        button, .download {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
            text-decoration: none;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            margin-top: 20px;
        }
        th, td {
            padding: 14px;
            text-align: left;
            border-bottom: 1px solid #e2e8f0;
        }
        th { background: #1e293b; color: white; }
        .present { color: green; font-weight: bold; }
        .actions {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-top: 20px;
        }
    </style>
</head>
<body>

    <h1>FACE TRACK AI</h1>
    <p class="subtitle">AI Powered Face Recognition Attendance System</p>

    <div class="cards">
        <div class="card">
            <p>Total Students</p>
            <div class="number">{{ total_students }}</div>
        </div>
        <div class="card">
            <p>Present Today</p>
            <div class="number">{{ present_today }}</div>
        </div>
        <div class="card">
            <p>Total Records</p>
            <div class="number">{{ total_records }}</div>
        </div>
    </div>

    <h2>Attendance Records</h2>

    <div class="actions">
        <form method="GET">
            <input name="search" placeholder="Search name or ID"
                   value="{{ search }}">
            <button type="submit">Search</button>
        </form>

        <a class="download" href="/export">Download CSV</a>
    </div>

    <table>
        <tr>
            <th>Student ID</th>
            <th>Student Name</th>
            <th>Date</th>
            <th>Time</th>
            <th>Status</th>
        </tr>
        {% for row in records %}
        <tr>
            <td>{{ row[0] }}</td>
            <td>{{ row[1] }}</td>
            <td>{{ row[2] }}</td>
            <td>{{ row[3] }}</td>
            <td class="present">Present</td>
        </tr>
        {% else %}
        <tr>
            <td colspan="5">No attendance records found.</td>
        </tr>
        {% endfor %}
    </table>

</body>
</html>
"""

@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT student_id) FROM attendance")
    total_students = cursor.fetchone()[0]

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute(
        "SELECT COUNT(DISTINCT student_id) FROM attendance WHERE date=?",
        (today,)
    )
    present_today = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_records = cursor.fetchone()[0]

    if search:
        cursor.execute("""
            SELECT student_id, student_name, date, time
            FROM attendance
            WHERE student_id LIKE ? OR student_name LIKE ?
            ORDER BY date DESC, time DESC
        """, (f"%{search}%", f"%{search}%"))
    else:
        cursor.execute("""
            SELECT student_id, student_name, date, time
            FROM attendance
            ORDER BY date DESC, time DESC
        """)

    records = cursor.fetchall()
    conn.close()

    return render_template_string(
        HTML,
        records=records,
        total_students=total_students,
        present_today=present_today,
        total_records=total_records,
        search=search
    )

@app.route("/export")
def export():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_id, student_name, date, time
        FROM attendance
        ORDER BY date DESC, time DESC
    """)

    records = cursor.fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Student ID", "Student Name", "Date", "Time", "Status"])

    for row in records:
        writer.writerow(list(row) + ["Present"])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=attendance.csv"}
    )

if __name__ == "__main__":
    app.run(debug=True)
