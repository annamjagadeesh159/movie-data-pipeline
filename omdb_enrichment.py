import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv
from db_connection import get_db_connection

load_dotenv()


def enrich_movies():

    api_key = os.getenv("OMDB_API_KEY")

    if not api_key:
        raise ValueError("OMDB_API_KEY is missing from .env file")

    # Read MovieLens files
    movies = pd.read_csv("data/raw/movies.csv")
    links = pd.read_csv("data/raw/links.csv")

    # Combine movie and IMDb IDs
    movie_data = movies.merge(links, on="movieId")

    # Test with only 50 movies to limit API requests
    movie_data = movie_data.dropna(subset=["imdbId"]).head(50)

    records = []

    for row in movie_data.itertuples(index=False):

        imdb_id = f"tt{int(row.imdbId):07d}"

        url = "https://www.omdbapi.com/"

        params = {
            "i": imdb_id,
            "apikey": api_key
        }

        try:
            response = requests.get(
                url,
                params=params,
                timeout=15
            )

            data = response.json()

            if data.get("Response") == "True":

                director = data.get("Director")
                plot = data.get("Plot")
                box_office = data.get("BoxOffice")

                records.append((
                    imdb_id,
                    director if director != "N/A" else None,
                    plot if plot != "N/A" else None,
                    box_office if box_office != "N/A" else None,
                    int(row.movieId)
                ))

                print("Enriched:", row.title)

            else:
                print("OMDb data unavailable:", row.title)

        except requests.RequestException as error:
            print("API request failed:", error)

        time.sleep(1)

    if not records:
        print("No movie details were enriched.")
        return

    # Update MySQL database
    db = get_db_connection()
    cursor = db.cursor()

    try:
        sql = """
        UPDATE movies
        SET imdb_id = %s,
            director = %s,
            plot = %s,
            box_office = %s
        WHERE movie_id = %s
        """

        cursor.executemany(sql, records)
        db.commit()

        print("Movie enrichment completed!")
        print("Total movies enriched:", len(records))

    except Exception:
        db.rollback()
        raise

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    enrich_movies()