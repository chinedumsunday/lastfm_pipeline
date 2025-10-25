import pandas as pd 
import numpy as np 
import json
import logging 

logging.basicConfig(filename="logs/quality.logs", level=logging.INFO)

def drop_missing(df):
    number_of_missing = df.isna().sum()
    logging.info(f"Missing values before dropping: \n{number_of_missing}")
    df = df.dropna()
    missing_value_after = df.isna().sum()
    logging.info(f"Missing value after dropping: \n{missing_value_after}")
    return df

def check_duplicates(df):
    number_of_duplicates = df.duplicated().sum()
    logging.info(f"Number of duplicate rows: {number_of_duplicates}")
    if number_of_duplicates > 0:
        df = df.drop_duplicates()
        logging.info("Duplicate rows dropped.")
    return df

def add_timestamp(df):
    df['fetched_timestamp'] = pd.Timestamp.now()
    logging.info("Timestamp column added.")
    print(df.head())
    return df

def save_csv(df):
    filename = "data/cleaned_music_data.csv"
    df.to_csv(filename, index=False)
    logging.info(f"Cleaned data saved to {filename}")

