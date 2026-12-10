Movie Data Pipeline

1. Project Overview

This project implements an ETL (Extract, Transform, Load) pipeline using the MovieLens dataset and the OMDb API.

The pipeline extracts movie and rating information from CSV files, cleans and transforms the data, enriches movie metadata using the OMDb API, and stores the results in a SQLite relational database.

SQL queries are used to analyze movie ratings, genres, release years, and director information.

2. Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Requests
- Python-dotenv
- MovieLens Dataset
- OMDb API

3. Project Structure

```text
Movie_Data_Pipeline/
│
├── data/
│   ├── movies.csv
│   ├── ratings.csv
│   └── links.csv
│
├── etl.py
├── schema.sql
├── create_tables.py
├── populate_genres.py
├── queries.sql
├── run_queries.py
├── extract_year.py
├── test_omdb.py
├── check_db.py
├── verify_genres.py
├── final_check.py
├── README.md
└── .gitignore
```

4. Database Design

The project uses SQLite and contains five tables:

- movies: Stores movie ID, title, genres, and release year.
- ratings:Stores user IDs, movie IDs, ratings, and timestamps.
- genres: Stores unique movie genres.
- movie_genres:Maps movies to their corresponding genres.
- omdb_details:Stores IMDb ID, director, plot, and box office information.

Table Relationships

- One movie can have multiple ratings.
- One movie can belong to multiple genres.
- One genre can be associated with multiple movies.
- The `movie_genres` table manages the many-to-many relationship.
- OMDb metadata is associated with movies through `movieId`.
 5. ETL Pipeline

 Extract

- Read `movies.csv` and `ratings.csv` using Pandas.
- Read `links.csv` to obtain IMDb IDs.

Transform

- Remove duplicate records.
- Handle missing values.
- Convert columns into appropriate data types.
- Extract release years from movie titles.
- Enrich movie metadata using the OMDb API.

 Load

- Store movie and rating data in SQLite.
- Store OMDb information in the `omdb_details` table.
- Populate normalized genre and movie-genre tables.
- Use duplicate-safe database inserts to support repeated pipeline runs.

 6. How to Run the Project

Step 1: Clone the repository

```bash
git clone https://github.com/mahendransneha010-commits/Movie_Data_Pipeline.git
cd Movie_Data_Pipeline
```

Step 2: Create a virtual environment

```bash
python -m venv venv
```

Step 3: Activate the environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

Step 4: Install dependencies

```bash
pip install pandas requests python-dotenv
```

Step 5: Configure the OMDb API key

Create a `.env` file in the project root:

```text
OMDB_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your own OMDb API key.

Do not upload the `.env` file or API key to GitHub.

Step 6: Create the database schema

```bash
python create_tables.py
```

Step 7: Run the ETL pipeline

```bash
python etl.py
```

Step 8: Populate genre relationships

```bash
python populate_genres.py
```

 Step 9: Execute SQL analysis

```bash
python run_queries.py
```

Step 10: Verify database records

```bash
python final_check.py
```

7. SQL Analysis and Results

The project includes SQL queries to answer the following questions:

1. Which movie has the highest average rating?

- **Shawshank Redemption, The (1994)**
- Average rating: 4.43
- Total ratings: 317

 2. What are the top five genres with the highest average rating?

| Genre | Average Rating |
|---|---:|
| Film-Noir | 3.92 |
| War | 3.81 |
| Documentary | 3.80 |
| Drama | 3.66 |
| Crime | 3.66 |

3. Which director has the most movies?

- Director: Robert Rodriguez
- Number of movies: 2

**Note:** This result is based only on the 196 movies currently enriched with OMDb metadata. It does not represent a complete director analysis of all 9,742 movies.

4. What is the average rating of movies released each year?

The pipeline calculates the average rating and total number of ratings for each release year.

The available query results cover release years from 1902 to 2018.

8. Database Verification

The final database contains:

| Table | Record Count |
|---|---:|
| Movies | 9,742 |
| Ratings | 100,836 |
| Genres | 19 |
| Movie-genre relationships | 22,050 |
| OMDb details | 196 |

9. Challenges and Solutions

- Missing movie information: Used the OMDb API to enrich movie records.
- Movie title mismatches: Used IMDb IDs from `links.csv` for more accurate API lookups.
- Duplicate records: Used duplicate-safe database insertion.
- Missing release years:Extracted release years from movie titles.
- API errors: Used request timeouts and error handling.

10. Limitations

- OMDb enrichment is currently limited to 196 movie records.
- The ETL script processes OMDb requests in controlled batches of up to 50 requests per run.
- Director analysis is limited to movies with available OMDb metadata.
- API request limits and availability may affect the number of movies enriched.

11. Future Improvements

- Use PostgreSQL or MySQL for larger datasets.
- Add structured logging and automated retry mechanisms.
- Improve API request management and enrichment coverage.
- Schedule the ETL pipeline.
- Add additional data validation and monitoring.

12. Conclusion

This project demonstrates an end-to-end ETL pipeline that combines CSV-based movie data with external API information and stores the results in a relational database for SQL analysis.

It demonstrates data extraction, transformation, API integration, relational database design, and SQL querying using Python.

