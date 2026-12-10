import pandas as pd
from db_connection import get_db_connection


def load_genres():

    movies = pd.read_csv("data/raw/movies.csv")

    db = get_db_connection()
    cursor = db.cursor()

    try:
        genre_set = set()
        movie_genre_list = []

        for row in movies.itertuples(index=False):
            genres = str(row.genres).split("|")

            for genre in genres:
                if genre != "(no genres listed)":
                    genre_set.add(genre)
                    movie_genre_list.append((int(row.movieId), genre))

        # Insert unique genres
        genre_sql = """
        INSERT INTO genres (genre_name)
        VALUES (%s)
        ON DUPLICATE KEY UPDATE genre_name = VALUES(genre_name)
        """

        cursor.executemany(
            genre_sql,
            [(genre,) for genre in genre_set]
        )

        # Get genre IDs
        cursor.execute("SELECT genre_id, genre_name FROM genres")
        genre_mapping = {
            name: genre_id
            for genre_id, name in cursor.fetchall()
        }

        # Insert movie-genre relationships
        relationship_sql = """
        INSERT INTO movie_genres (movie_id, genre_id)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE genre_id = VALUES(genre_id)
        """

        relationship_records = [
            (movie_id, genre_mapping[genre])
            for movie_id, genre in movie_genre_list
        ]

        cursor.executemany(relationship_sql, relationship_records)

        db.commit()

        print("Genres loaded successfully!")
        print("Total unique genres:", len(genre_set))
        print("Total movie-genre relationships:", len(relationship_records))

    except Exception:
        db.rollback()
        raise

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    load_genres()