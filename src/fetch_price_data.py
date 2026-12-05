from pathlib import Path
import requests
import pandas as pd

# Define API endpoint and output path
API_URL = "https://api.energy-charts.info/v2/price"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_FILE = PROJECT_ROOT / "data" / "germany_price_2023_2024.csv"

datasets = []

# Retrieve electricity prices for each year
for year in [2023, 2024]:
    params = {
        "bzn": "DE-LU",
        "start": f"{year}-01-01",
        "end": f"{year}-12-31",
    }

    response = requests.get(API_URL, params, timeout=120)
    response.raise_for_status()
    payload = response.json()

    df_price = pd.json_normalize(payload["data"])
    df_price.columns = df_price.columns.str.replace("values.", "", regex=False)

    datasets.append(df_price)

    print(f"{year}: {len(df_price)} records retrieved")
    print("Interval (minutes):", payload["interval_minutes"])
    print("Data licence:", payload["license"])

# Combine and save both annual datasets
df_price = pd.concat(datasets, ignore_index=True)
df_price.to_csv(OUTPUT_FILE, index=False)

print("Total records:", len(df_price))
print("Columns:", df_price.columns.tolist())
print("Dataset saved to:", OUTPUT_FILE)