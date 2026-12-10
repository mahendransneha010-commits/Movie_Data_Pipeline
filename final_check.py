
import sqlite3

conn = sqlite3.connect("movie_data.db")

tables = [
    "movies",
    "ratings",
    "genres",
    "movie_genres",
    "omdb_details"
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count}")

conn.close()
