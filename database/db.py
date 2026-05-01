import sqlite3
from flask import g
from werkzeug.security import generate_password_hash

DATABASE = "spendly.db"


def get_db():
    """Get a database connection with row_factory and foreign keys enabled."""
    if "db" not in g:
        conn = sqlite3.connect(DATABASE)
        conn.execute("PRAGMA foreign_keys = ON")
        conn.row_factory = sqlite3.Row
        g.db = conn
    return g.db


def init_db():
    """Initialize the database tables."""
    conn = get_db()
    cursor = conn.cursor()

    # Users table
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "name TEXT NOT NULL, "
        "email TEXT UNIQUE NOT NULL, "
        "password_hash TEXT NOT NULL, "
        "created_at TEXT DEFAULT (datetime('now'))"
        ")"
    )

    # Expenses table
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS expenses ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "user_id INTEGER NOT NULL, "
        "amount REAL NOT NULL, "
        "category TEXT NOT NULL, "
        "date TEXT NOT NULL, "
        "description TEXT, "
        "created_at TEXT DEFAULT (datetime('now')), "
        "FOREIGN KEY (user_id) REFERENCES users(id)"
        ")"
    )

    conn.commit()


def seed_db():
    """Seed the database with sample data for development."""
    conn = get_db()
    cursor = conn.cursor()

    # Check if already seeded
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] > 0:
        return  # Already seeded

    # Insert demo user
    password_hash = generate_password_hash("demo123")
    cursor.execute("""
        INSERT INTO users (name, email, password_hash)
        VALUES (?, ?, ?)
    """, ("Demo User", "demo@spendly.com", password_hash))

    user_id = cursor.lastrowid

    # Insert 8 sample expenses across all 7 categories
    expenses = [
        (user_id, 25.50, "Food", "2026-05-01", "Lunch at cafe"),
        (user_id, 50.00, "Transport", "2026-05-02", "Uber ride to office"),
        (user_id, 120.00, "Bills", "2026-05-03", "Electric bill"),
        (user_id, 45.00, "Health", "2026-05-04", "Pharmacy - medicine"),
        (user_id, 15.99, "Entertainment", "2026-05-05", "Movie ticket"),
        (user_id, 89.99, "Shopping", "2026-05-06", "New shoes"),
        (user_id, 35.00, "Other", "2026-05-07", "Miscellaneous item"),
        (user_id, 60.00, "Food", "2026-05-08", "Dinner with friends"),
    ]

    cursor.executemany("""
        INSERT INTO expenses (user_id, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
    """, expenses)

    conn.commit()
