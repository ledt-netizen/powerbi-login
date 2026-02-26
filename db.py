import sqlite3
from werkzeug.security import generate_password_hash

DB_NAME = "users.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def seed_admin():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    username = "admin"
    password_hash = generate_password_hash("123456")

    try:
        cur.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        conn.commit()
        print("✅ Created sample user: admin / 123456")
    except sqlite3.IntegrityError:
        print("ℹ️ Sample user already exists.")
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
    seed_admin()