
import sqlite3

DATABASE = "movie_data.db"
SCHEMA_FILE = "schema.sql"

conn = None

try:
    conn = sqlite3.connect(DATABASE)

    # Enable foreign key enforcement
    conn.execute("PRAGMA foreign_keys = ON")

    # Read and execute schema
    with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
        schema = file.read()

    conn.executescript(schema)

    print("Database schema created successfully!")

    # Display all tables
    tables = conn.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
          AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """).fetchall()

    print("\nDatabase tables:")

    for table in tables:
        print(table[0])

except (sqlite3.Error, OSError) as error:
    print("Database setup failed:", error)

finally:
    if conn:
        conn.close()
