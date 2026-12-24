import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

db_path = ROOT / "Database" / "bluestock_mf.db"
sql_path = ROOT / "Sql" / "queries.sql"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

with open(sql_path, "r", encoding="utf-8") as file:
    queries = file.read()

for number, query in enumerate(queries.split(";"), start=1):
    query = query.strip()

    if not query:
        continue

    print(f"\nQUERY {number}")
    try:
        cursor.execute(query)

        if cursor.description:
            print("Columns:", [col[0] for col in cursor.description])
            for row in cursor.fetchall():
                print(row)
        else:
            print("Query executed successfully.")

    except sqlite3.Error as error:
        print("SQL Error:", error)

conn.close()