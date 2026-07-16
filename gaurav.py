import sqlite3

# Connect to database
conn = sqlite3.connect("hiring_system.db")

cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    degree TEXT,
    salary INTEGER
)
""")

conn.commit()

print("Table created successfully.")

conn.close()