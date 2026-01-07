import sqlite3

conn = sqlite3.connect("student.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll TEXT UNIQUE,
    branch TEXT,
    semester TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")
