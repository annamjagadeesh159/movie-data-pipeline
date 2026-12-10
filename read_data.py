print("Program started!")

import pandas as pd

print("Pandas imported successfully!")

movies = pd.read_csv("data/raw/movies.csv")

print("Movies CSV loaded successfully!")

print(movies.head())
print("Total movies:", len(movies))