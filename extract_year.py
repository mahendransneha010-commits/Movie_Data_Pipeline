
import sqlite3
import pandas as pd
import re

# Read movie CSV
movies = pd.read_csv("data/movies.csv")

# Extract release year using regular expression
def extract_year(title):
    match = re.search(r"\((\d{4})\)\s*$", str(title))

    if match:
        return int(match.group(1))

    return None

# Apply transformation
movies["release_year"] = movies["title"].apply(extract_year)

# Connect to database
conn = sqlite3.connect("movie_data.db")
cursor = conn.cursor()

# Update release years
try:
    for _, row in movies.iterrows():
        cursor.execute("""
            UPDATE movies
            SET release_year = ?
            WHERE movieId = ?
        """, (row["release_year"], int(row["movieId"])))

    conn.commit()
    print("Release years updated successfully!")

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()

# Display sample results
print(movies[["title", "release_year"]].head(10))
