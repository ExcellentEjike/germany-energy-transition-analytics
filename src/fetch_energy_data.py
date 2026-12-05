from pathlib import Path

import requests
import pandas as pd

# API endpoint
API_URL = "https://api.energy-charts.info/v2/public_power"

# Project directory and output file
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_FILE = DATA_DIR / "germany_power_2023_2024.csv"


def fetch_energy_data():

    datasets = []

    for year in [2023, 2024]:

        print(f"Downloading data for {year}...")

        params = {
            "country": "de",
            "start": f"{year}-01-01",
            "end": f"{year}-12-31"
        }

        response = requests.get(
            API_URL, params=params, timeout=120
        )

        response.raise_for_status()
        payload = response.json()

        df = pd.json_normalize(payload["data"])

        df.columns = df.columns.str.replace(
            "values.", "", regex=False
        )

        datasets.append(df)

        print(f"{year}: {len(df):,} records retrieved.")

    combined = pd.concat(datasets, ignore_index=True)

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    combined.to_csv(OUTPUT_FILE, index=False)

    print(f"\nTotal records: {len(combined):,}")
    print(f"Dataset saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    fetch_energy_data()