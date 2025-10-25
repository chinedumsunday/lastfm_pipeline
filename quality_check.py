import pandas as pd 
import numpy as np 
import logging 

logging.basicConfig(filename="./logs/quality_check.log", level=logging.INFO)

def check_missing_value(df):
    null_count = df.isna().sum()
    logging.info(f"Missing Values in each column:\n{null_count}")
    return null_count

def check_duplicates(df):
    duplicate_count = df.duplicated().sum()
    logging.info(f"Number of duplicate rows: {duplicate_count}")
    return duplicate_count

def validate_data_types(df, expected_type):
    if df['listeners'].dtype != expected_type:
        logging.info(f"actual listeners datatype is {df['listeners'].dtype}, expected datatype is {expected_type} consider casting")
        df['listeners'] = pd.to_numeric(df['listeners'], errors='coerce')
        logging.info("listeners column casted to numeric type")
    else:
        logging.info("Data type validation for listeners passed.")
    if df['playcount'].dtype != expected_type:
        logging.info(f"actual playcount datatype is {df['playcount'].dtype}, expected datatype is {expected_type} consider casting")
        df['playcount'] = pd.to_numeric(df['playcount'], errors='coerce')
        logging.info("playcount column casted to numeric type")    
    else:
        logging.info("data type validation passed for playcount")
