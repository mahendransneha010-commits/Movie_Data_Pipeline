
-- =====================================
-- MOVIE DATA PIPELINE
-- FINAL DATABASE SCHEMA
-- =====================================

-- 1. Movies table already exists.
-- Existing columns:
-- movieId, title, genres, release_year

-- 2. Genres table
CREATE TABLE IF NOT EXISTS genres (
    genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name TEXT NOT NULL UNIQUE
);

-- 3. Movie genres relationship table
CREATE TABLE IF NOT EXISTS movie_genres (
    movieId INTEGER NOT NULL,
    genre_id INTEGER NOT NULL,

    PRIMARY KEY (movieId, genre_id),

    FOREIGN KEY (movieId)
        REFERENCES movies(movieId),

    FOREIGN KEY (genre_id)
        REFERENCES genres(genre_id)
);

-- 4. Ratings table already exists.
-- Existing columns:
-- userId, movieId, rating, timestamp

-- 5. OMDb details table
CREATE TABLE IF NOT EXISTS omdb_details (
    movieId INTEGER PRIMARY KEY,
    imdb_id TEXT UNIQUE,
    director TEXT,
    plot TEXT,
    box_office TEXT,

    FOREIGN KEY (movieId)
        REFERENCES movies(movieId)
);

