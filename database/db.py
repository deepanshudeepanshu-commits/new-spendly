import sqlite3
import os
from datetime import date
from werkzeug.security import generate_password_hash

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, '..', 'spendly.db')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now'))
        )
    ''')
    db.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    db.commit()
    db.close()


def seed_db():
    db = get_db()
    cursor = db.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    if count > 0:
        db.close()
        return

    password_hash = generate_password_hash("demo123")
    db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@spendly.com", password_hash)
    )

    cursor = db.execute("SELECT id FROM users WHERE email = ?", ("demo@spendly.com",))
    user_id = cursor.fetchone()[0]

    today = date.today()
    expenses = [
        (user_id, 450.00, "Food", today.replace(day=2).isoformat(), "Lunch at office canteen"),
        (user_id, 150.00, "Transport", today.replace(day=4).isoformat(), "Auto to railway station"),
        (user_id, 1800.00, "Bills", today.replace(day=5).isoformat(), "Electricity bill"),
        (user_id, 750.00, "Health", today.replace(day=7).isoformat(), "Pharmacy medicines"),
        (user_id, 500.00, "Entertainment", today.replace(day=9).isoformat(), "Movie tickets"),
        (user_id, 2200.00, "Shopping", today.replace(day=11).isoformat(), "New kurta from Myntra"),
        (user_id, 350.00, "Food", today.replace(day=12).isoformat(), "Dinner at restaurant"),
        (user_id, 600.00, "Other", today.replace(day=13).isoformat(), "Gift for friend"),
    ]

    db.executemany(
        "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
        expenses
    )

    db.commit()
    db.close()
