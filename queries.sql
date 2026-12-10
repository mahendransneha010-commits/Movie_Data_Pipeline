-- 1. Check total movies
SELECT COUNT(*) AS total_movies
FROM movies;

-- 2. Check total ratings
SELECT COUNT(*) AS total_ratings
FROM ratings;

-- 3. Find the 10 most-rated movies
SELECT
    m.title,
    COUNT(r.rating) AS total_ratings
FROM movies m
JOIN ratings r
    ON m.movieId = r.movieId
GROUP BY m.movieId, m.title
ORDER BY total_ratings DESC
LIMIT 10;

-- 4. Find the top 10 highest-rated movies
-- Consider only movies with at least 50 ratings
SELECT
    m.title,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM movies m
JOIN ratings r
    ON m.movieId = r.movieId
GROUP BY m.movieId, m.title
HAVING COUNT(r.rating) >= 50
ORDER BY average_rating DESC
LIMIT 10;

-- 5. Find rating distribution
SELECT
    rating,
    COUNT(*) AS total
FROM ratings
GROUP BY rating
ORDER BY rating;

-- 6. Find users who submitted the most ratings
SELECT
    userId,
    COUNT(*) AS total_ratings
FROM ratings
GROUP BY userId
ORDER BY total_ratings DESC
LIMIT 10;

-- 7. Find movies without ratings
SELECT
    m.movieId,
    m.title
FROM movies m
LEFT JOIN ratings r
    ON m.movieId = r.movieId
WHERE r.movieId IS NULL;

SELECT
    m.release_year,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM movies m
JOIN ratings r
    ON m.movieId = r.movieId
WHERE m.release_year IS NOT NULL
GROUP BY m.release_year
ORDER BY m.release_year;

-- Query 9: Genre-wise movie count
SELECT
    g.genre_name,
    COUNT(mg.movieId) AS total_movies
FROM genres g
JOIN movie_genres mg
    ON g.genre_id = mg.genre_id
GROUP BY g.genre_name
ORDER BY total_movies DESC;


-- Query 10: Average rating by genre
SELECT
    g.genre_name,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM genres g
JOIN movie_genres mg
    ON g.genre_id = mg.genre_id
JOIN ratings r
    ON mg.movieId = r.movieId
GROUP BY g.genre_name
ORDER BY average_rating DESC;