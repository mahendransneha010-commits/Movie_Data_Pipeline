# Movie Data Pipeline

## 1. Project Overview

This project implements a small ETL (Extract, Transform, Load) pipeline using the MovieLens dataset and OMDb API.

The pipeline extracts movie and rating information from CSV files, cleans and transforms the data, enriches movie information using the OMDb API, and stores the results in a SQLite relational database.

## 2. Technologies Used

- Python
- Pandas
- SQLite
- SQL
- Requests
- Python-dotenv
- MovieLens Dataset
- OMDb API

## 3. Project Structure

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
├── queries.sql
├── run_queries.py
├── populate_genres.py
├── extract_year.py
├── test_omdb.py
├── check_db.py
├── verify_genres.py
├── README.md
└── .gitignore
```

## 4. Database Design

The project uses SQLite with the following tables:

- **movies:** Stores movie ID, title, genres, and release year.
- **ratings:** Stores user ratings and timestamps.
- **genres:** Stores unique movie genres.
- **movie_genres:** Maps movies to their genres.
- **omdb_details:** Stores IMDb ID, director, plot, and box office information.

## 5. ETL Pipeline

### Extract
- Read movies.csv and ratings.csv using Pandas.
- Read links.csv to obtain IMDb IDs.

### Transform
- Remove duplicate records.
- Handle missing values.
- Convert columns into appropriate data types.
- Extract release years from movie titles.
- Enrich movie information using OMDb API.

### Load
- Store movie and rating data in SQLite.
- Store OMDb information in the omdb_details table.
- Use duplicate-safe inserts to support repeated pipeline runs.

## 6. How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Movie_Data_Pipeline
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install pandas requests python-dotenv
```

### Step 5: Configure the OMDb API key

Create a `.env` file in the project root:

```text
OMDB_API_KEY=YOUR_API_KEY
```

Do not upload your API key to GitHub.

### Step 6: Run the ETL pipeline

```bash
python etl.py
```

### Step 7: Run SQL analysis

```bash
python run_queries.py
```

## 7. SQL Analysis

The project includes SQL queries to analyze:

1. Movie with the highest average rating.
2. Top five genres with the highest average rating.
3. Director with the most movies.
4. Average movie rating by release year.

## 8. Challenges and Solutions

- **Missing movie information:** Used the OMDb API to enrich movie records.
- **Movie title mismatches:** Used IMDb IDs from links.csv for more accurate API lookups.
- **Duplicate records:** Used duplicate-safe database insertion.
- **Missing release years:** Extracted years from movie titles using Pandas.
- **API errors:** Added request timeouts and error handling.

## 9. Future Improvements

- Use PostgreSQL or MySQL for larger datasets.
- Add logging and automated retry mechanisms.
- Process API requests in controlled batches.
- Schedule the ETL pipeline.
- Add data validation and monitoring.

## 10. Conclusion

This project demonstrates an end-to-end ETL pipeline that combines CSV-based movie data with external API information and stores the results in a relational database for SQL analysis.