import pandas as pd
import sqlite3
import logging
import csv

logging.basicConfig(filename='logs/load_log.log',level=logging.INFO)

def load_data_to_csv(df, filename):
    try:
        df.to_csv(filename, index=False)
        logging.info(f"Data successfully loaded to {filename}")
    except Exception as e:
        print(f"Error loading data to CSV: {e}")

def create__load_db(database_name,csv_file,table_name):
    try:
        with sqlite3.connect(database_name) as conn:
            logging.info(f'database created {database_name}')
            cursor = conn.cursor()
            create_table = f"""
            CREATE TABLE IF NOT EXISTS {table_name}(
            song TEXT,
            artist TEXT,
            url TEXT,
            duration INT,
            listeners INT,
            playcount INT,
            image_url TEXT,
            fetched_timestamp timestamp);"""
            cursor.execute(create_table)
            logging.info("table created for tracks")
            with open(csv_file, 'r') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    cursor.execute(f"""INSERT INTO {table_name} (song,artist,url,duration,listeners,playcount,image_url,fetched_timestamp)"""
                                    f"""VALUES (?,?,?,?,?,?,?,?);""", row)
                conn.commit()
                logging.info(f"data inserted into {table_name} table")
    except Exception as e:
            logging.error(f"Error in database operations: {e}")