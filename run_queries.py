import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("movie_data.db")

# Read SQL queries
with open("queries.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Execute queries individually
cursor = conn.cursor()

for query in sql_script.split(";"):
    if query.strip():
        try:
            cursor.execute(query)

            if cursor.description:
                print("\nQuery Result:")
                for row in cursor.fetchall():
                    print(row)

        except sqlite3.Error as error:
            print("SQL Error:", error)

conn.close()
print("\nAll queries executed.")