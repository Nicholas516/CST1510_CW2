from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ----------------

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
PARAMS = {"format": "geojson", "minmagnitude": 2.5, "limit": 500}
RECORDS_KEY = "features"          # the key that holds the list of records

RENAME = {
    "properties_mag": "magnitude",
    "properties_place": "place",
    "properties_time": "time",
    "properties_url": "url",
}
KEEP = ["magnitude", "place", "time", "depth_km", "latitude", "longitude", "url"]
MUST_HAVE = ["magnitude", "place"]

RAW_FILE = Path(__file__).parent / "DATA" / "earthquake_raw.csv"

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
    """Rename, split coordinates, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    # USGS geometry.coordinates is an array [longitude, latitude, depth].
    # json_normalize keeps it as one column, so split it manually.
    coords = df["geometry_coordinates"].apply(pd.Series)
    coords.columns = ["longitude", "latitude", "depth_km"]
    df = pd.concat([df, coords], axis=1)

    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)

    # USGS time is epoch milliseconds -> convert to readable datetime
    df["time"] = pd.to_datetime(df["time"], unit="ms")
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


def fetch_earthquakes():
    """Fetch earthquakes and return a tidy DataFrame (or None)."""
    data = get_data(URL, PARAMS)
    if data is None:
        return None
    table = make_table(data, RECORDS_KEY)
    return tidy_data(table)


if __name__ == "__main__":
    table = fetch_earthquakes()
    if table is not None:
        print(table.head())
        save_data(table, RAW_FILE)
