import os
import mysql.connector
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_db_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# Test database connection
if __name__ == "__main__":

    try:
        db = get_db_connection()

        if db.is_connected():
            print("Database connected successfully!")

        db.close()
        print("Database connection closed.")

    except mysql.connector.Error as error:
        print("Database connection failed:", error)
