# Movie Data Engineering Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python and MySQL.

It extracts movie and rating data from the MovieLens Small dataset, transforms and cleans the data using Python, enriches movie information using the OMDb API, and loads the processed data into a relational MySQL database.

## Architecture

MovieLens CSV Files → Python ETL Pipeline → OMDb API Enrichment → MySQL Database → SQL Analytics

## Technologies Used

- Python
- Pandas
- MySQL 8.0
- MySQL Connector
- OMDb API
- SQL
- Git and GitHub

## Dataset

MovieLens Small Dataset:

- Movies: 9,742
- Ratings: 100,836
- Users: 610

Source: https://grouplens.org/datasets/movielens/

## Database Design

The project contains four relational tables:

1. **movies** – Movie details, release year, director, plot, and box office.
2. **genres** – Unique movie genres.
3. **movie_genres** – Relationship between movies and genres.
4. **ratings** – User ratings and timestamps.

## ETL Process

### 1. Extract
- Read movies, ratings, and links CSV files using Pandas.

### 2. Transform
- Extract release years from movie titles.
- Convert Unix timestamps into datetime values.
- Identify and process movie genres.
- Prepare data for database insertion.

### 3. Load
- Insert movies, genres, genre relationships, and ratings into MySQL.
- Use duplicate-key handling to support repeatable ETL execution.

### 4. Enrichment
- Use the OMDb API to retrieve additional movie information.
- Enrich movies with director, plot, and box-office details.

**Current implementation:** OMDb enrichment is limited to five movies for testing.

## SQL Analytics

The project includes queries to:

1. Find the highest average-rated movies.
2. Find the top five genres by average rating.
3. Identify the director with the most movies.
4. Calculate average movie ratings by release year.

## Project Structure

```text
movie-data-pipeline/
│
├── data/
│   └── raw/
│       ├── movies.csv
│       ├── ratings.csv
│       └── links.csv
│
├── db_connection.py
├── read_data.py
├── transform_data.py
├── transform_genres.py
├── load_movies.py
├── load_genres.py
├── load_ratings.py
├── omdb_enrichment.py
├── etl.py
├── schema.sql
├── queries.sql
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd movie-data-pipeline
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your MySQL credentials and OMDb API key.

### 5. Set up the database

Execute `schema.sql` in MySQL Workbench.

### 6. Download the dataset

Download the MovieLens Small dataset and place `movies.csv`, `ratings.csv`, and `links.csv` inside `data/raw/`.

### 7. Run the ETL pipeline

```bash
python etl.py
```

### 8. Execute SQL analytics

Run the queries from `queries.sql` in MySQL Workbench.

## Pipeline Execution Results

The initial successful pipeline execution processed:

- 9,742 movies
- 19 unique genres
- 22,050 movie-genre relationships
- 100,836 ratings
- 5 movies enriched through OMDb

Execution time: approximately 15.91 seconds.

## Future Improvements

- Extend OMDb enrichment to the full dataset while respecting API limits.
- Add logging and improved error handling.
- Automate pipeline execution.
- Add data quality checks and reporting.
- Build a dashboard for movie analytics.

## Author

Jagadeesh Annam