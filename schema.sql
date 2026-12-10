
-- ==========================================
-- MOVIE DATA PIPELINE - DATABASE SCHEMA
-- ==========================================

PRAGMA foreign_keys = ON;

-- 1. Movies table
CREATE TABLE IF NOT EXISTS movies (
    movieId INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    genres TEXT,
    release_year INTEGER
);

-- 2. Ratings table
CREATE TABLE IF NOT EXISTS ratings (
    userId INTEGER NOT NULL,
    movieId INTEGER NOT NULL,
    rating REAL NOT NULL,
    timestamp INTEGER,
    PRIMARY KEY (userId, movieId),
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
);

-- 3. Genres table
CREATE TABLE IF NOT EXISTS genres (
    genre_id INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name TEXT NOT NULL UNIQUE
);

-- 4. Movie-Genre relationship table
CREATE TABLE IF NOT EXISTS movie_genres (
    movieId INTEGER NOT NULL,
    genre_id INTEGER NOT NULL,
    PRIMARY KEY (movieId, genre_id),
    FOREIGN KEY (movieId) REFERENCES movies(movieId),
    FOREIGN KEY (genre_id) REFERENCES genres(genre_id)
);

-- 5. OMDb details table
CREATE TABLE IF NOT EXISTS omdb_details (
    movieId INTEGER PRIMARY KEY,
    imdb_id TEXT UNIQUE,
    director TEXT,
    plot TEXT,
    box_office TEXT,
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
);

-- Indexes for commonly used joins
CREATE INDEX IF NOT EXISTS idx_ratings_movie
ON ratings(movieId);

CREATE INDEX IF NOT EXISTS idx_movie_genres_genre
ON movie_genres(genre_id);


