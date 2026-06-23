import sqlite3

def get_connection():

    return sqlite3.connect(
        "jarvis.db",
        check_same_thread=False
    )


conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT
)
""")

conn.commit()


def add_note(note):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes(note) VALUES(?)",
        (note,)
    )

    conn.commit()
    conn.close()


def get_notes():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT note FROM notes"
    )

    notes = cursor.fetchall()

    conn.close()

    return notes