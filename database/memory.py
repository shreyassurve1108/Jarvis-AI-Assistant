import sqlite3

def get_connection():

    return sqlite3.connect(
        "jarvis.db",
        check_same_thread=False
    )


conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_text TEXT,
    assistant_text TEXT
)
""")

conn.commit()


def save_memory(user_text, assistant_text):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO memory (user_text, assistant_text) VALUES (?, ?)",
        (user_text, assistant_text)
    )

    conn.commit()
    conn.close()


def get_last_conversations(limit=5):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_text, assistant_text FROM memory ORDER BY id DESC LIMIT ?",
        (limit,)
    )

    data = cursor.fetchall()

    conn.close()

    return data