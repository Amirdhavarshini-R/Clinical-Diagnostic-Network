# init_db.py
import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS predictions")

cursor.execute('''
CREATE TABLE predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    date TEXT,
    fpg REAL,
    ogtt REAL,
    insulin REAL,
    age INTEGER,
    pneumonia_result TEXT,
    diabetes_result TEXT,
    username TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
)
''')

print("✅ Database initialized with FPG & OGTT support.")
conn.commit()
conn.close()
