import sqlite3

conn = sqlite3.connect("Database/bluestock_mf.db")

with open("Database/schema.sql", "r") as file:
    schema = file.read()

conn.executescript(schema)
conn.commit()

print("SQL schema executed successfully!")

cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='index'")

print("Database indexes:")
for index in cursor.fetchall():
    print(index[0])

conn.close()