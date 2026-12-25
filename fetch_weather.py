from pathlib import Path

import pandas as pd
import requests
import streamlit as st

# ---- Settings: the only part you change for your own data ----------------

API_KEY = st.secrets["OPENWEATHER_API_KEY"]

URL = "https://api.openweathermap.org/data/2.5/weather"
PARAMS = {"appid": API_KEY, "units": "metric"}
RECORDS_KEY = None                # the reply is a single dict, not a list

RENAME = {
    "main_temp": "temp",
    "main_humidity": "humidity",
    "main_pressure": "pressure",
    "wind_speed": "wind_speed",
}
KEEP = ["name", "temp", "humidity", "pressure", "wind_speed", "description"]
MUST_HAVE = ["name"]

RAW_FILE = Path(__file__).parent / "DATA" / "weather_raw.csv"

# ---- The functions ----------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename, extract weather description, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    # OpenWeatherMap weather is an array, grab the first element's description
    df["description"] = df["weather"].apply(
        lambda w: w[0]["description"] if isinstance(w, list) and w else None
    )

    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


def fetch_city(city: str):
    """Fetch weather for one city and return a tidy DataFrame (or None)."""
    params = {**PARAMS, "q": city}
    data = get_data(URL, params)
    if data is None:
        return None
    table = make_table(data, RECORDS_KEY)
    return tidy_data(table)


if __name__ == "__main__":
    table = fetch_city("London")
    if table is not None:
        print(table.head())
        save_data(table, RAW_FILE)