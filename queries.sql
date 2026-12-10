-- Query 1: Find the highest average-rated movies
USE movie_pipeline;

SELECT
    m.movie_id,
    m.title,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM movies m
JOIN ratings r
    ON m.movie_id = r.movie_id
GROUP BY m.movie_id, m.title
HAVING COUNT(r.rating) >= 10
ORDER BY average_rating DESC
LIMIT 10;

-- Query 2: Find the Top 5 Genres by Average Rating.

SELECT
    g.genre_name,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM genres g
JOIN movie_genres mg
    ON g.genre_id = mg.genre_id
JOIN ratings r
    ON mg.movie_id = r.movie_id
GROUP BY g.genre_name
ORDER BY average_rating DESC
LIMIT 5;

-- Query 3: Find the Director Who Has Directed the Most Movies


SELECT
    director,
    COUNT(*) AS total_movies
FROM movies
WHERE director IS NOT NULL
  AND director != ''
GROUP BY director
ORDER BY total_movies DESC
LIMIT 1;

-- Query 4: Calculate Average Movie Rating by Release Year

SELECT
    m.release_year,
    ROUND(AVG(r.rating), 2) AS average_rating,
    COUNT(r.rating) AS total_ratings
FROM movies m
JOIN ratings r
    ON m.movie_id = r.movie_id
WHERE m.release_year IS NOT NULL
GROUP BY m.release_year
ORDER BY m.release_year;



