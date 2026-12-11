# Movie Data Pipeline

## 1. Project Overview

This project is an ETL pipeline built using Python, Pandas, SQLite, and the MovieLens dataset.

It reads movie and rating data from CSV files, cleans the data, extracts release years, and gets additional movie information such as director, plot, and box office collection from the OMDb API.

The processed data is stored in a SQLite database. SQL queries are used to analyse movie ratings, genres, release years, and directors.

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
├── create_tables.py
├── populate_genres.py
├── queries.sql
├── run_queries.py
├── extract_year.py
├── test_omdb.py
├── check_db.py
├── verify_genres.py
├── final_check.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 4. Database Design

I used SQLite to store the data. The database contains five tables:

- **movies:** Stores movie ID, title, genres, and release year.
- **ratings:** Stores user ID, movie ID, rating, and timestamp.
- **genres:** Stores unique movie genres.
- **movie_genres:** Connects movies with their genres.
- **omdb_details:** Stores IMDb ID, director, plot, and box office information.

### Table Relationships

- One movie can have multiple ratings.
- One movie can belong to multiple genres.
- One genre can belong to multiple movies.
- The `movie_genres` table handles the many-to-many relationship.
- The `omdb_details` table is connected to the `movies` table using `movieId`.

## 5. ETL Pipeline

### Extract

- Read `movies.csv` and `ratings.csv` using Pandas.
- Read `links.csv` to get IMDb IDs.

### Transform

- Removed duplicate records.
- Handled missing values.
- Converted columns into the required data types.
- Extracted release years from movie titles.
- Used IMDb IDs to get additional movie details from the OMDb API.

### Load

- Stored movie and rating data in SQLite.
- Stored OMDb information in the `omdb_details` table.
- Created genre records and movie-genre relationships.
- Used `INSERT OR IGNORE` to avoid inserting duplicate records when running the pipeline again.

## 6. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/mahendransneha010-commits/Movie_Data_Pipeline.git
cd Movie_Data_Pipeline
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the environment

For Windows PowerShell:

```powershell
venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add the OMDb API key

Create a `.env` file in the project folder and add your API key:

```text
OMDB_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your own API key.

Do not upload the `.env` file to GitHub.

### Step 6: Create the database tables

```bash
python create_tables.py
```

### Step 7: Run the ETL pipeline

```bash
python etl.py
```

### Step 8: Populate genre data

```bash
python populate_genres.py
```

### Step 9: Run SQL queries

```bash
python run_queries.py
```

### Step 10: Check database records

```bash
python final_check.py
```

## 7. SQL Analysis and Results

I wrote SQL queries to answer the questions given in the assignment.

### 1. Which movie has the highest average rating?

- Movie: Shawshank Redemption, The (1994)
- Average rating: 4.43
- Total ratings: 317

### 2. What are the top five genres by average rating?

| Genre | Average Rating |
|---|---:|
| Film-Noir | 3.92 |
| War | 3.81 |
| Documentary | 3.80 |
| Drama | 3.66 |
| Crime | 3.66 |

### 3. Which director has the most movies?

- Director: Alfred Hitchcock
- Number of movies: 9

This result is based on the 796 movies with OMDb information. It does not cover all 9,742 movies in the dataset.

### 4. What is the average rating of movies released each year?

The query calculates the average rating and total number of ratings for each release year.

The results cover movies released between 1902 and 2018.

## 8. Database Verification

After running the pipeline, I checked the number of records in each table.

| Table | Record Count |
|---|---:|
| Movies | 9,742 |
| Ratings | 100,836 |
| Genres | 19 |
| Movie-genre relationships | 22,050 |
| OMDb details | 796 |

## 9. Challenges Faced

- **Getting movie details:** Some movie titles did not match correctly in the API. I used IMDb IDs from `links.csv` instead.
- **Duplicate records:** Used `INSERT OR IGNORE` to avoid duplicate entries.
- **Missing release years:** Extracted the year from the movie title.
- **API errors:** Used request timeouts and error handling.
- **API request limit:** Processed movie details in batches to control the number of API requests.

## 10. Limitations

- OMDb details are currently available for 796 out of 9,742 movies.
- The script is configured to process up to 500 OMDb requests per run.
- Director analysis is based only on movies with available OMDb details.
- The number of enriched movies depends on API availability and request limits.

## 11. Future Improvements

- Use MySQL or PostgreSQL for a larger database.
- Add better logging and retry handling.
- Enrich more movie records using the API.
- Schedule the ETL pipeline to run automatically.
- Add more data validation.

## 12. Conclusion

Through this project, I learned how to build an ETL pipeline using Python and SQLite. I worked with CSV files, cleaned and transformed data using Pandas, integrated an external API, designed database tables, and wrote SQL queries to analyse the data.

This project helped me understand how data moves from source files into a database and how SQL can be used to get useful information from it.