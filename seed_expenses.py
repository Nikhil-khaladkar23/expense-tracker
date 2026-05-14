import sqlite3
import random
from datetime import datetime, timedelta

# Import the database name from the project's db.py to avoid hardcoding
from database.db import DATABASE

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def seed_expenses(user_id, count, months):
    categories_config = {
        "Food": {"range": (50, 800), "weight": 30, "descriptions": ["Lunch at office", "Dinner at home", "Street food snack", "Grocery shopping", "Cafe coffee"]},
        "Transport": {"range": (20, 500), "weight": 20, "descriptions": ["Auto rickshaw", "Uber ride", "Petrol refill", "Metro card topup", "Bus fare"]},
        "Bills": {"range": (200, 3000), "weight": 10, "descriptions": ["Electricity bill", "Water bill", "Internet recharge", "Phone bill", "Rent payment"]},
        "Health": {"range": (100, 2000), "weight": 5, "descriptions": ["Pharmacy meds", "Doctor consultation", "Health checkup", "Vitamin supplements", "Dental clinic"]},
        "Entertainment": {"range": (100, 1500), "weight": 5, "descriptions": ["Movie ticket", "Netflix subscription", "Gaming zone", "Bowling", "Live concert"]},
        "Shopping": {"range": (200, 5000), "weight": 20, "descriptions": ["New t-shirt", "Amazon order", "Gift for friend", "Footwear", "Electronics accessory"]},
        "Other": {"range": (50, 1000), "weight": 10, "descriptions": ["Stationery", "Laundry", "Donation", "Random purchase", "Parking fee"]},
    }

    cat_list = list(categories_config.keys())
    weights = [categories_config[c]["weight"] for c in cat_list]

    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        expenses = []

        today = datetime.now()
        start_date = today - timedelta(days=months * 30)

        for _ in range(count):
            category = random.choices(cat_list, weights=weights, k=1)[0]
            cfg = categories_config[category]

            amount = round(random.uniform(*cfg["range"]), 2)
            description = random.choice(cfg["descriptions"])

            # Random date within the range
            random_days = random.randint(0, months * 30)
            expense_date = (start_date + timedelta(days=random_days)).strftime("%Y-%m-%d")

            expenses.append((user_id, amount, category, expense_date, description))

        cursor.executemany(
            "INSERT INTO expenses (user_id, amount, category, date, description) VALUES (?, ?, ?, ?, ?)",
            expenses
        )
        conn.commit()

        # Collect date range for confirmation
        all_dates = [e[3] for e in expenses]
        min_date = min(all_dates)
        max_date = max(all_dates)

        print(f"Successfully inserted {len(expenses)} expenses.")
        print(f"Date range: {min_date} to {max_date}")
        print("\nSample of 5 records:")

        # Fetch sample
        cursor.execute("SELECT * FROM expenses WHERE user_id = ? ORDER BY RANDOM() LIMIT 5", (user_id,))
        for row in cursor.fetchall():
            # Changed currency symbol to avoid encoding issues on some Windows terminals
            print(f"Date: {row['date']}, Category: {row['category']}, Amount: Rs {row['amount']}, Description: {row['description']}")

    except Exception as e:
        conn.rollback()
        print(f"Error seeding expenses: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    # Arguments passed from /seed-expense: 2 5 3
    seed_expenses(2, 5, 3)
