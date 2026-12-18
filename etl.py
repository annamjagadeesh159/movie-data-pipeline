
import time

from load_movies import load_movies
from load_genres import load_genres
from load_ratings import load_ratings
from omdb_enrichment import enrich_movies


def run_pipeline():

    
    print("MOVIE DATA ETL PIPELINE working")
    

    start_time = time.time()

    try:
        print("\nStep 1: Loading movies...")
        load_movies()

        print("\nStep 2: Loading genres...")
        load_genres()

        print("\nStep 3: Loading ratings...")
        load_ratings()

        print("\nStep 4: Enriching movie details...")
        enrich_movies()

        end_time = time.time()

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY")
        print("Execution time:",
              round(end_time - start_time, 2), "seconds")

    except Exception as error:
        print("\nETL PIPELINE FAILED!")
        print("Error:", error)


if __name__ == "__main__":
    run_pipeline()
