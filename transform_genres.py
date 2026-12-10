
import pandas as pd

# Read movies dataset
movies = pd.read_csv("data/raw/movies.csv")

# Store unique genres
unique_genres = set()

# Store movie-to-genre relationships
movie_genre_list = []

for _, row in movies.iterrows():

    movie_id = row["movieId"]
    genres = str(row["genres"]).split("|")

    for genre in genres:

        if genre == "(no genres listed)":
            continue

        unique_genres.add(genre)

        movie_genre_list.append({
            "movie_id": int(movie_id),
            "genre_name": genre
        })

# Create genre DataFrame
genres_df = pd.DataFrame(
    {"genre_name": sorted(unique_genres)}
)

# Create movie-genre DataFrame
movie_genres_df = pd.DataFrame(movie_genre_list)

# Display results
print("Unique Genres:")
print(genres_df)

print("\nMovie Genre Relationships:")
print(movie_genres_df.head(10))

print("\nTotal Unique Genres:", len(genres_df))
print("Total Movie-Genre Relationships:", len(movie_genres_df))
