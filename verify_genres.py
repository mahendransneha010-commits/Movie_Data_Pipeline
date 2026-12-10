import sqlite3

conn = sqlite3.connect("movie_data.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM genres")
print("Total genres:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM movie_genres")
print("Total movie-genre relationships:", cursor.fetchone()[0])

cursor.execute("""
    SELECT m.title, g.genre_name
    FROM movies m
    JOIN movie_genres mg ON m.movieId = mg.movieId
    JOIN genres g ON mg.genre_id = g.genre_id
    WHERE m.movieId = 1
""")

print("\nToy Story genres:")

for row in cursor.fetchall():
    print(row)

conn.close()