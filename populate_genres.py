
import sqlite3
import pandas as pd

# Read movies CSV
movies = pd.read_csv("data/movies.csv")

# Connect to database
conn = sqlite3.connect("movie_data.db")
conn.execute("PRAGMA foreign_keys = ON")

cursor = conn.cursor()

try:
    for _, row in movies.iterrows():

        movie_id = int(row["movieId"])
        if pd.isna(row["genres"]):
            continue

        genres = row["genres"].split("|")
    

        for genre in genres:

            # Ignore empty or invalid genres
            genre = genre.strip()

            if not genre or genre == "(no genres listed)":
                continue

            # Insert genre if it doesn't exist
            cursor.execute("""
                INSERT INTO genres (genre_name)
                VALUES (?)
                ON CONFLICT(genre_name) DO NOTHING
            """, (genre,))

            # Get genre ID
            cursor.execute("""
                SELECT genre_id
                FROM genres
                WHERE genre_name = ?
            """, (genre,))

            genre_id = cursor.fetchone()[0]

            # Insert movie-genre relationship
            cursor.execute("""
                INSERT INTO movie_genres (movieId, genre_id)
                VALUES (?, ?)
                ON CONFLICT(movieId, genre_id) DO NOTHING
            """, (movie_id, genre_id))

    conn.commit()
    print("Genres populated successfully!")

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()
