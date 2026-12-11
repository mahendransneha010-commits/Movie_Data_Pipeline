
import pandas as pd
import sqlite3
import requests
import os
import time
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("OMDB_API_KEY")

OMDB_URL = "https://www.omdbapi.com/"

# Test batch: process only 10 new movies initially
MAX_OMDB_REQUESTS = 500

print("Starting ETL Pipeline...")

# 1. EXTRACT
movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")
links = pd.read_csv("data/links.csv")

print("Movies extracted:", len(movies))
print("Ratings extracted:", len(ratings))

# 2. TRANSFORM
print("Cleaning data...")

movies = movies.drop_duplicates(subset=["movieId"])
ratings = ratings.drop_duplicates(subset=["userId", "movieId"])

movies = movies.dropna(subset=["movieId", "title"])
ratings = ratings.dropna(subset=["userId", "movieId", "rating"])

movies["movieId"] = movies["movieId"].astype(int)
ratings["userId"] = ratings["userId"].astype(int)
ratings["movieId"] = ratings["movieId"].astype(int)
ratings["rating"] = ratings["rating"].astype(float)

movies["release_year"] = pd.to_numeric(
    movies["title"].str.extract(r"\((\d{4})\)\s*$")[0],
    errors="coerce"
)

# 3. LOAD
conn = sqlite3.connect("movie_data.db")

try:
    conn.execute("PRAGMA foreign_keys = ON")

    with open("schema.sql", "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    # Insert movies without deleting existing records
    for _, row in movies.iterrows():
        year = row["release_year"]

        conn.execute("""
            INSERT OR IGNORE INTO movies
            (movieId, title, genres, release_year)
            VALUES (?, ?, ?, ?)
        """, (
            int(row["movieId"]),
            row["title"],
            row["genres"],
            int(year) if pd.notna(year) else None
        ))

    # Insert ratings without creating duplicates
    for _, row in ratings.iterrows():
        conn.execute("""
            INSERT OR IGNORE INTO ratings
            (userId, movieId, rating, timestamp)
            VALUES (?, ?, ?, ?)
        """, (
            int(row["userId"]),
            int(row["movieId"]),
            float(row["rating"]),
            int(row["timestamp"])
        ))

    conn.commit()

    print("MovieLens data loaded safely.")

    # 4. OMDb ENRICHMENT
    if not API_KEY:
        raise ValueError("OMDB_API_KEY missing in .env")

    existing_ids = {
        row[0] for row in conn.execute(
            "SELECT movieId FROM omdb_details"
        ).fetchall()
    }

    success = 0
    not_found = 0
    errors = 0
    requests_made = 0

    print("Starting OMDb enrichment...")

    for _, movie in movies.iterrows():

        movie_id = int(movie["movieId"])

        # Skip already enriched movies
        if movie_id in existing_ids:
            continue

        if requests_made >= MAX_OMDB_REQUESTS:
            print("Test batch limit reached.")
            break

        title = movie["title"].rsplit(" (", 1)[0]
        year = movie["release_year"]
        imdb_row = links.loc[links["movieId"] == movie_id, "imdbId"]

        if imdb_row.empty or pd.isna(imdb_row.iloc[0]):
            print("IMDb ID missing:", title)
            continue

        imdb_id = str(int(imdb_row.iloc[0])).zfill(7)
        params = {
            "i": "tt" + imdb_id,
            "apikey": API_KEY
        }
        if pd.notna(year):
            params["y"] = int(year)

        try:
            response = requests.get(
                OMDB_URL,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            data = response.json()
            requests_made += 1

            if data.get("Response") == "True":

                conn.execute("""
                    INSERT OR IGNORE INTO omdb_details
                    (movieId, imdb_id, director, plot, box_office)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    movie_id,
                    data.get("imdbID"),
                    data.get("Director"),
                    data.get("Plot"),
                    data.get("BoxOffice")
                ))

                success += 1
                existing_ids.add(movie_id)

            else:
                not_found += 1
                print("Not found:", title, "-", data.get("Error"))

            if requests_made % 5 == 0:
                conn.commit()
                print("API requests completed:", requests_made)

            time.sleep(0.2)

        except (requests.RequestException, ValueError) as error:
            errors += 1
            print("Error for", title, ":", error)

    conn.commit()

    print("\nETL Pipeline Summary")
    print("Successful OMDb records:", success)
    print("Movies not found:", not_found)
    print("API errors:", errors)
    print("OMDb records in database:",
          conn.execute(
              "SELECT COUNT(*) FROM omdb_details"
          ).fetchone()[0])

    print("Total movies:",
          conn.execute("SELECT COUNT(*) FROM movies").fetchone()[0])

    print("Total ratings:",
          conn.execute("SELECT COUNT(*) FROM ratings").fetchone()[0])

    print("ETL Pipeline completed!")

except Exception as error:
    conn.rollback()
    print("ETL Pipeline failed:", error)

finally:
    conn.close()
