import sqlite3
import sys

db_path = sys.argv[1]

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

for table in ["users", "recipes"]:
    try:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{db_path} - {table} rows:", count)
    except sqlite3.OperationalError as e:
        print(f"{db_path} - {table} error:", e)

conn.close()
