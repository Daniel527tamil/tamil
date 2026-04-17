import sqlite3
from datetime import datetime

DB = "tamil_core.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            input TEXT,
            output TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_event(event_type, input_data, output_data):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        INSERT INTO logs (type, input, output, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        event_type,
        str(input_data),
        str(output_data),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()