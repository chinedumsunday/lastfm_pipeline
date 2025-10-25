import sqlite3
import logging
import csv
import pandas as pd

def connect_db(database):
    db = sqlite3.connect(database)
    logging.info(f"Connected to database: {database}")
    return db

def get_top10_artist_by_playcount(db, table_name):
    cursor = db.cursor()
    query = f""" SELECT artist, sum(playcount) as total_playcount
    FROM {table_name}
    GROUP BY artist
    ORDER BY total_playcount DESC
    LIMIT 10;"""
    cursor.execute(query)
    results = cursor.fetchall()
    columns = [description[0] for description in cursor.description]
    with open("./reports/top10", 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(results)
    top10_df = pd.DataFrame(results, columns=columns)
    return top10_df
    logging.info("Top 10 artists by playcount report generated.")

def most_streamed_songs_today(db, table_name):
    cursor = db.cursor()
    query = f""" SELECT song, artist, playcount 
    FROM {table_name}
    WHERE DATE(fetched_timestamp) = current_date
    LIMIT 20"""
    cursor.execute(query)
    results = cursor.fetchall()
    with open("./reports/most_streamed", 'w', newline='') as file:
        writer = csv.writer(file)
        col = [description[0] for description in cursor.description]
        writer.writerow(col)
        writer.writerows(results)
    top_most_streamed = pd.DataFrame(results, columns = col)
    return top_most_streamed
    logging.info("Most streamed songs today report generated.") 

def listeners_to_playcount_ratio(db, table_name):
    cursor = db.cursor()
    query = f""" SELECT song, artist, listeners, playcount,
    ROUND(CAST(listeners AS FLOAT) / playcount, 2) AS ratio
    FROM {table_name}
    ORDER BY ratio DESC
    LIMIT 20;"""
    cursor.execute(query)
    results = cursor.fetchall()
    with open("./reports/listeners_to_playcount_ratio", 'w', newline='') as file:
        writer = csv.writer(file)
        col = [description[0] for description in cursor.description]
        writer.writerow(col)
        writer.writerows(results)
    ratio_df = pd.DataFrame(results, columns=col)
    return ratio_df
    logging.info("Listeners to playcount ratio report generated.")

def playcount_growth_overtime(db, table_name):
    cursor = db.cursor()
    query = f""" SELECT 
    artist,
    song,
    DATE(fetched_timestamp) AS fetch_date,
    playcount - LAG(playcount) OVER (
        PARTITION BY artist, song ORDER BY DATE(fetched_timestamp)
    ) AS daily_growth
    FROM {table_name};
    """
    cursor.execute(query)
    results = cursor.fetchall()
    with open("./reports/growth_overtime", 'w', newline='') as file:
        writer = csv.writer(file)
        col = [description[0] for description in cursor.description]
        writer.writerow(col)    
        writer.writerows(results)
    growth_df = pd.DataFrame(results, columns=col)
    return growth_df
    logging.info("Playcount growth over time report generated.")

