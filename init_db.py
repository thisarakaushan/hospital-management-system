import sqlite3

conn = sqlite3.connect('database.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS appointments
             (ID INTEGER PRIMARY KEY AUTOINCREMENT,
              name TEXT,
              age INTEGER,
              gender TEXT,
              location TEXT,
              phone TEXT,
              scheduled_time TEXT)''')

conn.commit()
conn.close()
print("✅ New database created")
