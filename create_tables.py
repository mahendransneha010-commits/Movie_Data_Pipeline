
import sqlite3

# Connect to existing database
conn = sqlite3.connect("movie_data.db")

# Enable foreign key enforcement
conn.execute("PRAGMA foreign_keys = ON")

# Read schema.sql
with open("schema.sql", "r") as file:
    schema = file.read()

# Execute SQL commands
conn.executescript(schema)

print("Database tables created successfully!")

# Display all tables
cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

print("\nExisting database tables:")

for table in cursor.fetchall():
    print(table[0])

conn.close()
