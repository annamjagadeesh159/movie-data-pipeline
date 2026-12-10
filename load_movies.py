
import pandas as pd
import re

from db_connection import get_db_connection


def load_movies():

    # Read movies CSV
    movies = pd.read_csv("data/raw/movies.csv")

    # Extract release year
    def extract_year(title):
        match = re.search(r"\((\d{4})\)$", str(title))
        return int(match.group(1)) if match else None

    movies["release_year"] = movies["title"].apply(extract_year)

    # Connect to MySQL
    db = get_db_connection()
    cursor = db.cursor()

    try:
        sql = """
        INSERT INTO movies (movie_id, title, release_year)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
        title = VALUES(title),
        release_year = VALUES(release_year)
        """

        records = [
            (
                int(row.movieId),
                row.title,
                int(row.release_year)
                if pd.notna(row.release_year) else None
            )
            for row in movies.itertuples(index=False)
        ]

        cursor.executemany(sql, records)
        db.commit()

        print("Movies loaded successfully!")
        print("Total movies:", len(records))

    except Exception:
        db.rollback()
        raise

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    load_movies()
