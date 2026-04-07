import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE = os.getenv('DATABASE_URI', 'portfolio.db')

def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    db.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    db.commit()
    db.close()

def add_message(name, email, message):
    db = get_db()
    db.execute('INSERT INTO messages (name, email, message) VALUES (?, ?, ?)', (name, email, message))
    db.commit()
    db.close()

def get_messages():
    db = get_db()
    messages = db.execute('SELECT * FROM messages ORDER BY timestamp DESC').fetchall()
    db.close()
    return messages

def add_visitor(ip):
    db = get_db()
    db.execute('INSERT INTO visitors (ip) VALUES (?)', (ip,))
    db.commit()
    db.close()

def get_visitor_count():
    db = get_db()
    count = db.execute('SELECT COUNT(*) FROM visitors').fetchone()[0]
    db.close()
    return count