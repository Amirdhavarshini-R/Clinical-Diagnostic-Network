import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Add a new column for patient name
cursor.execute("ALTER TABLE predictions ADD COLUMN patient_name TEXT")

conn.commit()
conn.close()

print("✅ Column 'patient_name' added successfully.")
