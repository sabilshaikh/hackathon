import sqlite3
from datetime import datetime

conn = sqlite3.connect("triage.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    translated TEXT,
    type TEXT,
    severity TEXT,
    priority TEXT,
    response TEXT,
    timestamp TEXT
)
""")

conn.commit()


def save_incident(data):
    cursor.execute("""
    INSERT INTO incidents (message, translated, type, severity, priority, response, timestamp)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["original"],
        data["translated"],
        data["type"],
        data["severity"],
        data["priority"],
        data["response"],
        datetime.now().isoformat()
    ))

    conn.commit()


def get_all_incidents():
    cursor.execute("SELECT * FROM incidents ORDER BY id DESC")
    return cursor.fetchall()
