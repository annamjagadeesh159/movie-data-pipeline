
CREATE DATABASE IF NOT EXISTS movie_pipeline;

USE movie_pipeline;


-- 1. Movies table
CREATE TABLE IF NOT EXISTS movies (
    movie_id INT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    release_year SMALLINT NULL,
    imdb_id VARCHAR(20),
    director VARCHAR(255),
    plot TEXT,
    box_office VARCHAR(30)
);


-- 2. Genres table
CREATE TABLE IF NOT EXISTS genres (
    genre_id INT AUTO_INCREMENT PRIMARY KEY,
    genre_name VARCHAR(100) NOT NULL UNIQUE
);


-- 3. Movie and genre mapping table
CREATE TABLE IF NOT EXISTS movie_genres (
    movie_id INT NOT NULL,
    genre_id INT NOT NULL,

    PRIMARY KEY (movie_id, genre_id),

    FOREIGN KEY (movie_id)
        REFERENCES movies(movie_id),

    FOREIGN KEY (genre_id)
        REFERENCES genres(genre_id)
);


-- 4. Ratings table
CREATE TABLE IF NOT EXISTS ratings (
    user_id INT NOT NULL,
    movie_id INT NOT NULL,
    rating DECIMAL(2,1) NOT NULL,
    rated_at DATETIME NOT NULL,

    PRIMARY KEY (user_id, movie_id),

    FOREIGN KEY (movie_id)
        REFERENCES movies(movie_id)
);


-- Indexes for analytical queries
CREATE INDEX idx_ratings_movie
ON ratings(movie_id);

CREATE INDEX idx_movie_genres_genre
ON movie_genres(genre_id);
