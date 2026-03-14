import sqlite3


def create_table():
    """Create the chat logs table if it doesn't exist."""
    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT NOT NULL,
        bot_response TEXT NOT NULL,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_chat(user, bot):
    """Save a chat exchange to the database."""
    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO logs (user_message, bot_response) VALUES (?, ?)",
        (user, bot)
    )

    conn.commit()
    conn.close()


def get_history(limit=50):
    """Retrieve recent chat history."""
    conn = sqlite3.connect("chatlogs.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_message, bot_response, timestamp FROM logs ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows