
import mysql.connector
from dotenv import load_dotenv
import os

# Load database credentials
load_dotenv()

def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# Test database connection
try:
    connection = get_db_connection()

    if connection.is_connected():
        print("MySQL Connected Successfully!")

    connection.close()

except mysql.connector.Error as error:
    print("Database Connection Failed:", error)
