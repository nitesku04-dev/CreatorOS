import sqlite3
from pathlib import Path

DB_PATH = Path("../storage/creatoros.db")

DB_PATH.parent.mkdir(exist_ok=True)

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS content (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        research TEXT,
        script TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def save_content(topic, research, script):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO content(topic,research,script) VALUES(?,?,?)",
        (topic, research, script)
    )

    conn.commit()
    conn.close()
