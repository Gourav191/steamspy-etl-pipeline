import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection(logger):
    try:
        conn=psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_DBNAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            )
        return conn
    except psycopg.Error:
        logger.exception("Failed to connect to DB")
        return None
