import sqlite3

DB_NAME = "memory.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            message TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_message(user_id, message):
    conn = sqlite3.connect(DB_NAME)
    conn.execute("INSERT INTO memory (user_id, message) VALUES (?, ?)", (user_id, message))
    conn.commit()
    conn.close()

def get_last_messages(user_id, limit=10):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.execute(
        "SELECT message FROM memory WHERE user_id=? ORDER BY id DESC LIMIT ?",
        (user_id, limit)
    )
    messages = [row[0] for row in cur.fetchall()]
    conn.close()
    return messages
