import sqlite3

DB_FILE = "ceps.db"

conn = sqlite3.connect(DB_FILE)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("SELECT * FROM ceps LIMIT 5")
rows = cursor.fetchall()

for row in rows:
    print(dict(row))

conn.close()
