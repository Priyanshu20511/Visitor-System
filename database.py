import sqlite3

conn = sqlite3.connect("visitors.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS visitors (
    id INTEGER PRIMARY KEY,
    name TEXT,
    first_visit TEXT,
    last_visit TEXT,
    visit_count INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS visits (
    visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    timestamp TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")