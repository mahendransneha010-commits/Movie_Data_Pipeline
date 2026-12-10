
import sqlite3

conn = sqlite3.connect("schema_test.db")

try:
    with open("schema.sql", "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
    ).fetchall()

    print("Tables created successfully:")

    for table in tables:
        print(table[0])

except sqlite3.Error as error:
    print("Database error:", error)

finally:
    conn.close()
