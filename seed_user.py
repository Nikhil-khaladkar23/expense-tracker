import sqlite3
import random
from werkzeug.security import generate_password_hash
from datetime import datetime

DATABASE = "spendly.db"

def get_db_connection():
    """Create a database connection directly (without Flask context)"""
    conn = sqlite3.connect(DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def seed_user():
    first_names = ["Aarav", "Aditya", "Arjun", "Ananya", "Bhavya", "Ishaan", "Kavya", "Meera", "Rahul", "Siddharth", "Tanvi", "Zoya"]
    last_names = ["Sharma", "Verma", "Gupta", "Malhotra", "Iyer", "Reddy", "Patel", "Singh", "Chatterjee", "Nair", "Joshi", "Khan"]

    conn = get_db_connection()
    cursor = conn.cursor()

    user_created = False
    while not user_created:
        first = random.choice(first_names)
        last = random.choice(last_names)
        name = f"{first} {last}"

        # Email: derived from name with 2-3 digit suffix
        suffix = random.randint(10, 999)
        email = f"{first.lower()}.{last.lower()}{suffix}@gmail.com"

        # Check uniqueness
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone() is None:
            password_hash = generate_password_hash("password123")
            created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            cursor.execute(
                "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (name, email, password_hash, created_at)
            )
            conn.commit()
            user_id = cursor.lastrowid
            print(f"User created successfully:")
            print(f"ID: {user_id}")
            print(f"Name: {name}")
            print(f"Email: {email}")
            user_created = True

    conn.close()

if __name__ == "__main__":
    seed_user()