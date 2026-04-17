import os
import sqlite3
from datetime import datetime

# ----------------------------
# 🧠 DATABASE CORE (LOCAL NOW → POSTGRES LATER)
# ----------------------------

DB_PATH = "tamil_ai.db"


# ----------------------------
# 🚀 INITIALIZE DATABASE
# ----------------------------
def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # AI command logs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ai_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT,
            response TEXT,
            timestamp TEXT
        )
    """)

    # Drone mission logs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drone_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            result TEXT,
            timestamp TEXT
        )
    """)

    # Crop vision logs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vision_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_path TEXT,
            result TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


# ----------------------------
# 🤖 SAVE AI COMMAND LOG
# ----------------------------
def log_ai(command, response):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO ai_logs (command, response, timestamp)
        VALUES (?, ?, ?)
    """, (command, str(response), datetime.now().isoformat()))

    conn.commit()
    conn.close()


# ----------------------------
# 🚁 SAVE DRONE LOG
# ----------------------------
def log_drone(action, result):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO drone_logs (action, result, timestamp)
        VALUES (?, ?, ?)
    """, (action, str(result), datetime.now().isoformat()))

    conn.commit()
    conn.close()


# ----------------------------
# 🌾 SAVE VISION LOG
# ----------------------------
def log_vision(image_path, result):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO vision_logs (image_path, result, timestamp)
        VALUES (?, ?, ?)
    """, (image_path, str(result), datetime.now().isoformat()))

    conn.commit()
    conn.close()


# ----------------------------
# 📡 FETCH RECENT LOGS (FOR DASHBOARD)
# ----------------------------
def get_recent_logs(limit=10):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM ai_logs ORDER BY id DESC LIMIT ?
    """, (limit,))

    logs = cursor.fetchall()
    conn.close()

    return logs