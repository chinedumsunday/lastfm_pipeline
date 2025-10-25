import requests
import json
import os
import logging

logging.basicConfig(filename="logs/logs.log", level = logging.INFO,
                    format = '%(asctime)s:%(levelname)s:%(message)s')


def extract_music_data(url):
    tracks = []
    try:
        response = requests.get(url)
        logging.info(f"Data extracted from {url} with status code {response.status_code}")  
        results = response.json()
        for track in results['tracks']['track']:
            play = [track['name'], track['artist']['name'], track['url'], track['duration'], track['listeners'], track['playcount'], track['image'][0]['#text']]
            tracks.append(play)
        return tracks
    except Exception as e:
        logging.error(f"Error during data extraction: {e}")
        return None

def tracks_to_df(tracks, col_list):
    import pandas as pd
    try:
        df = pd.DataFrame(tracks, columns=col_list)
        logging.info("Data converted to DataFrame")
        return df
    except Exception as e:
        logging.error(f"Error converting tracks to DataFrame: {e}")
        return None



