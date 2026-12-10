
import pandas as pd
import re

# Read CSV files
movies = pd.read_csv("data/raw/movies.csv")
ratings = pd.read_csv("data/raw/ratings.csv")

# 1. Extract release year from movie title
def extract_year(title):
    match = re.search(r"\((\d{4})\)$", str(title))

    if match:
        return int(match.group(1))

    return None

movies["release_year"] = movies["title"].apply(extract_year)

# 2. Convert Unix timestamp into readable datetime
ratings["rated_at"] = pd.to_datetime(
    ratings["timestamp"],
    unit="s",
    errors="coerce"
)

# 3. Check missing values
print("Missing values in movies:")
print(movies.isnull().sum())

print("\nMissing values in ratings:")
print(ratings.isnull().sum())

# 4. Check duplicate records
print("\nDuplicate movies:", movies.duplicated(subset=["movieId"]).sum())

print(
    "Duplicate ratings:",
    ratings.duplicated(subset=["userId", "movieId"]).sum()
)

# 5. Display transformed data
print("\nTransformed Movies:")
print(movies[["movieId", "title", "release_year", "genres"]].head())

print("\nTransformed Ratings:")
print(ratings[["userId", "movieId", "rating", "rated_at"]].head())
