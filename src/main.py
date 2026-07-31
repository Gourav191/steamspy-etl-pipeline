from logger import setup_logger
from extract import extract
from transform import transform_data
from load import load_game
from db import get_connection


def main():
    logger=setup_logger()
    conn=get_connection(logger)
    if conn is None:
        return
    count=0
    try:
        for raw_game in extract(logger):
            transformed=transform_data(raw_game)
            load_game(logger,conn,transformed)

            count+=1

            if (count%100)==0:
                logger.info(f"Processed {count} games")
    finally:
        conn.close()
        

if __name__ == "__main__":
    main()