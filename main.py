import pandas
import logging
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("LASTFM_API_KEY")
os.makedirs("logs", exist_ok=True)
logging.basicConfig(filename="logs/main.log", level=logging.INFO)
col_list = ['song','artist', 'url', 'duration', 'listeners', 'playcount', 'image_url']

from extract_music import extract_music_data, tracks_to_df
from quality_check import check_duplicates, check_missing_value, validate_data_types
from queries import get_top10_artist_by_playcount, playcount_growth_overtime, most_streamed_songs_today, listeners_to_playcount_ratio,connect_db
from load import load_data_to_csv, create__load_db
from transform_music import drop_missing, add_timestamp, save_csv

try:
    os.makedirs("data", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    url = f"http://ws.audioscrobbler.com/2.0/?method=chart.gettoptracks&api_key={api_key}&format=json"
    data = extract_music_data(url)
    logging.info(f"Data fetched from api")
    df = tracks_to_df(data, col_list=col_list)
    df = drop_missing(df)
    df = add_timestamp(df)
    logging.info(f"{check_duplicates(df)} duplicate rows found")
    validate_data_types(df, "numeric")
    print(df.dtypes)
    logging.info(f"{check_missing_value(df)} missing values found")
    load_data_to_csv(df, "data/music_data.csv")
    logging.info("Data loaded to CSV")
    db = create__load_db("music_trends", "data/music_data.csv", "music_data")
    logging.info("Data loaded to database")
    db = connect_db("music_trends")
    top10 = get_top10_artist_by_playcount(db,"music_data")
    logging.info("Top 10 artists by playcount fetched")
    playcount_g = playcount_growth_overtime(db, "music_data")
    logging.info("Playcount growth over time fetched")
    most_Streamed = most_streamed_songs_today(db, "music_data")
    logging.info("Most streamed songs today fetched")
    listeners = listeners_to_playcount_ratio(db, "music_data")
    logging.info("Listeners to playcount ratio fetched")
    print("ETL pipeline executed successfully. ✅")
except Exception as e:
    logging.error(f"Error in ETL pipeline: {e}")

