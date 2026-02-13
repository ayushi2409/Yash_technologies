import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )

def init_db():
    # Initial connection to create DB if it doesn't exist
    conn = pymysql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"))
    try:
        with conn.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {os.getenv('DB_NAME')}")
            cursor.execute(f"USE {os.getenv('DB_NAME')}")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS nutrition_logs (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    food_name VARCHAR(100),
                    calories INT,
                    protein FLOAT,
                    carbs FLOAT,
                    fats FLOAT,
                    log_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        conn.commit()
    finally:
        conn.close()
