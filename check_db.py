
import sqlite3

conn = sqlite3.connect("movie_data.db")
cursor = conn.cursor()

# Check existing columns
cursor.execute("PRAGMA table_info(movies)")

columns = [column[1] for column in cursor.fetchall()]

# Add release_year if missing
if "release_year" not in columns:
    cursor.execute(
        "ALTER TABLE movies ADD COLUMN release_year INTEGER"
    )
    conn.commit()
    print("release_year added successfully!")
else:
    print("release_year already exists!")

# Display updated columns
cursor.execute("PRAGMA table_info(movies)")

print("\nUpdated movies table:")
for column in cursor.fetchall():
    print(column)

conn.close()

