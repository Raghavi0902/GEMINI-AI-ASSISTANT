import sqlite3
import os

# Get project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create database folder if it doesn't exist
DB_FOLDER = os.path.join(BASE_DIR, "database")
os.makedirs(DB_FOLDER, exist_ok=True)

# Database path
DB_PATH = os.path.join(DB_FOLDER, "chat.db")

# Connect to SQLite
conn = sqlite3.connect(DB_PATH, check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT
)
""")

conn.commit()

def save_chat(question, answer):
    cursor.execute(
        "INSERT INTO chats(question, answer) VALUES (?, ?)",
        (question, answer)
    )
    conn.commit()