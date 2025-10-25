# Music Trends ETL Pipeline

A comprehensive Python-based ETL (Extract, Transform, Load) pipeline that fetches top music tracks data from the Last.fm API, performs data quality checks, and generates analytical reports on music streaming trends.

## Features

* Fetches real-time top tracks data from Last.fm API
* Comprehensive data quality validation (duplicates, missing values, data types)
* Transforms and cleans raw music data
* Loads data into both CSV and SQLite database
* Generates 4 analytical reports:
  - Top 10 artists by playcount
  - Most streamed songs today
  - Listeners to playcount ratio
  - Playcount growth over time
* Automated logging for all operations
* Modular architecture for easy maintenance

## Prerequisites

* Python 3.x
* Last.fm API key (free at https://www.last.fm/api)

## Installation

1. Clone this repository or download the files

2. Install required dependencies:

```bash
pip install pandas numpy requests python-dotenv sqlite3
```

3. Create a `.env` file in the project root directory and add your Last.fm API key:

```
LASTFM_API_KEY=your_api_key_here
```

4. Create the following directory structure:

```
.
├── main.py
├── extract_music.py
├── transform_music.py
├── quality_check.py
├── queries.py
├── load.py
├── .env
├── data/
├── logs/
└── reports/
```

## Project Structure

```
.
├── main.py                    # Main orchestration script
├── extract_music.py           # API data extraction functions
├── transform_music.py         # Data transformation and cleaning
├── quality_check.py           # Data quality validation functions
├── queries.py                 # SQL queries and report generation
├── load.py                    # Data loading to CSV and database
├── .env                       # Environment variables (API key)
├── data/                      # Cleaned data storage
│   ├── music_data.csv
│   └── cleaned_music_data.csv
├── logs/                      # Log files for all operations
│   ├── main.log
│   ├── logs.log
│   ├── quality.logs
│   ├── quality_check.log
│   └── load_log.log
└── reports/                   # Generated analytical reports
    ├── top10
    ├── most_streamed
    ├── listeners_to_playcount_ratio
    └── growth_overtime
```

## Usage

Run the main script:

```bash
python main.py
```

The pipeline will:
1. Extract top tracks data from Last.fm API
2. Convert data to pandas DataFrame
3. Perform quality checks (missing values, duplicates, data types)
4. Clean and transform the data
5. Add timestamps to track data freshness
6. Load data to CSV and SQLite database
7. Execute analytical queries
8. Generate 4 comprehensive reports

## Database Schema

The `music_data` table contains:
* `song` - Track name
* `artist` - Artist name
* `url` - Last.fm track URL
* `duration` - Track duration
* `listeners` - Total unique listeners
* `playcount` - Total play count
* `image_url` - Album/track image URL
* `fetched_timestamp` - Timestamp when data was fetched

## Generated Reports

### 1. Top 10 Artists by Playcount (`reports/top10`)
Lists the top 10 artists with the highest total playcount across all their tracks.

### 2. Most Streamed Songs Today (`reports/most_streamed`)
Shows the top 20 most streamed songs based on current date's data.

### 3. Listeners to Playcount Ratio (`reports/listeners_to_playcount_ratio`)
Calculates the ratio of unique listeners to total plays, indicating song popularity concentration.

### 4. Playcount Growth Over Time (`reports/growth_overtime`)
Tracks daily playcount growth for each song, showing trending patterns.

## Data Quality Checks

The pipeline includes comprehensive quality validation:

* **Missing Value Detection**: Identifies and logs missing values in each column
* **Duplicate Detection**: Finds and removes duplicate rows
* **Data Type Validation**: Ensures numeric columns (listeners, playcount) have correct types
* **Automatic Type Casting**: Converts columns to appropriate types when needed

## Logging

All operations are logged to separate files in the `logs/` directory:
- `main.log` - Main pipeline execution logs
- `logs.log` - Data extraction logs
- `quality.logs` - Data transformation logs
- `quality_check.log` - Quality validation logs
- `load_log.log` - Data loading operation logs

## Error Handling

The pipeline includes robust error handling:
- Try-catch blocks for API requests
- Database operation error management
- Detailed error logging for debugging
- Graceful failure handling

## Future Enhancements

* **Automation**: Schedule pipeline to run daily/hourly using cron jobs or Apache Airflow
* Add data visualization dashboards (Plotly, Streamlit)
* Implement incremental data loading
* Add email notifications for pipeline failures
* Create REST API for querying music trends
* Implement data versioning and historical tracking
* Add support for multiple music platforms (Spotify, Apple Music)
* Build predictive models for trend forecasting
* Add unit tests and CI/CD pipeline

## Customization

### Adding New Queries

To add new analytical queries:

1. Create a new function in `queries.py`:
```python
def your_custom_query(db, table_name):
    cursor = db.cursor()
    query = f"""YOUR SQL QUERY HERE"""
    cursor.execute(query)
    results = cursor.fetchall()
    # Generate report...
```

2. Call it in `main.py`:
```python
result = your_custom_query(db, "music_data")
```

### Modifying Data Extraction

Edit the `extract_music_data()` function in `extract_music.py` to fetch different endpoints or additional data fields from the Last.fm API.

## API Rate Limits

Be mindful of Last.fm API rate limits:
* Standard rate limits apply
* Consider implementing request throttling for production use

## Dependencies

* **pandas**: Data manipulation and analysis
* **numpy**: Numerical operations
* **requests**: HTTP requests to Last.fm API
* **python-dotenv**: Environment variable management
* **sqlite3**: Database operations
* **logging**: Operation tracking and debugging
* **csv**: CSV file operations

## License

This project is open source and available for educational and personal use.

## Notes

* The pipeline fetches current top tracks data; historical tracking requires scheduled runs
* Ensure API key is valid and has sufficient quota
* All timestamps are in UTC
* Reports are overwritten on each run; implement versioning for historical tracking

## Troubleshooting

**API Connection Issues**: Verify your API key is correct in the `.env` file

**Missing Directories**: The script creates `data/`, `logs/`, and `reports/` directories automatically

**Database Lock Errors**: Ensure no other process is accessing the SQLite database

**Data Type Errors**: The pipeline automatically handles type conversion for numeric columns

## Contributing

Feel free to fork this project and submit pull requests for improvements or bug fixes.