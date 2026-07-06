import sqlite3

DB_NAME = "expense.db"


# -------------------------------
# Create Expense Table
# -------------------------------

def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# -------------------------------
# Create Budget Table
# -------------------------------

def create_budget_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budget(
            id INTEGER PRIMARY KEY,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# -------------------------------
# Add Expense
# -------------------------------

def add_expense(amount, category, date):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO expenses(amount, category, date)
        VALUES (?, ?, ?)
        """,
        (amount, category, date)
    )

    conn.commit()
    conn.close()


# -------------------------------
# Get All Expenses
# -------------------------------

def get_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, amount, category, date
        FROM expenses
        ORDER BY id ASC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# -------------------------------
# Delete One Expense
# -------------------------------

def delete_expense(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    # Check if table is empty
    cursor.execute("SELECT COUNT(*) FROM expenses")
    count = cursor.fetchone()[0]

    # Reset ID counter if no records remain
    if count == 0:
        cursor.execute("DELETE FROM sqlite_sequence WHERE name='expenses'")

    conn.commit()
    conn.close()


# -------------------------------
# Delete All Expenses
# -------------------------------

def delete_all_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses")

    cursor.execute("""
        DELETE FROM sqlite_sequence
        WHERE name='expenses'
    """)

    conn.commit()
    conn.close()


# -------------------------------
# Total Expense
# -------------------------------

def total_expense():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
    """)

    total = cursor.fetchone()[0]

    conn.close()

    if total is None:
        return 0.0

    return float(total)


# -------------------------------
# Save Budget
# -------------------------------

def save_budget(amount):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO budget(id, amount)
        VALUES (1, ?)
    """, (amount,))

    conn.commit()
    conn.close()


# -------------------------------
# Get Budget
# -------------------------------

def get_budget():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT amount
        FROM budget
        WHERE id=1
    """)

    data = cursor.fetchone()

    conn.close()

    if data is None:
        return 0.0

    return float(data[0])