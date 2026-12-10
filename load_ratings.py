import pandas as pd
from db_connection import get_db_connection


def load_ratings():

    ratings = pd.read_csv("data/raw/ratings.csv")

    # Convert Unix timestamp into datetime
    ratings["rated_at"] = pd.to_datetime(
        ratings["timestamp"],
        unit="s",
        errors="coerce"
    )

    db = get_db_connection()
    cursor = db.cursor()

    try:
        sql = """
        INSERT INTO ratings
        (user_id, movie_id, rating, rated_at)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        rating = VALUES(rating),
        rated_at = VALUES(rated_at)
        """

        records = [
            (
                int(row.userId),
                int(row.movieId),
                float(row.rating),
                row.rated_at.to_pydatetime()
                if pd.notna(row.rated_at) else None
            )
            for row in ratings.itertuples(index=False)
        ]

        cursor.executemany(sql, records)
        db.commit()

        print("Ratings loaded successfully!")
        print("Total ratings:", len(records))

    except Exception:
        db.rollback()
        raise

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    load_ratings()