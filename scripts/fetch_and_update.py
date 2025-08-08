import os
import requests
import psycopg2
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")
API_URL = os.getenv("API_URL")

DB_HOST = os.getenv("POSTGRES_HOST")
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASS = os.getenv("POSTGRES_PASSWORD")
DB_PORT = os.getenv("POSTGRES_PORT")

def fetch_and_store_stock(symbol="AAPL"):
    # 1. Fetch data from Alpha Vantage
    params = {
        "function": "TIME_SERIES_INTRADAY",
        "symbol": symbol,
        "interval": "1min",
        "apikey": API_KEY
    }
    r = requests.get(API_URL, params=params)
    data = r.json()

    # Parse the latest data point
    latest_timestamp = list(data["Time Series (1min)"].keys())[0]
    latest_data = data["Time Series (1min)"][latest_timestamp]

    price = latest_data["1. open"]
    volume = latest_data["5. volume"]

    # 2. Insert into Postgres
    conn = psycopg2.connect(
        host=DB_HOST, database=DB_NAME,
        user=DB_USER, password=DB_PASS, port=DB_PORT
    )
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO stock_data (symbol, price, volume, timestamp) VALUES (%s, %s, %s, %s)",
        (symbol, price, volume, latest_timestamp)
    )
    conn.commit()
    cur.close()
    conn.close()
    print(f"Inserted {symbol} at {price} volume {volume}")

if __name__ == "__main__":
    fetch_and_store_stock()
