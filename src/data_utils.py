
import argparse
import os
from datetime import datetime
import pandas as pd

OWID_URL = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
CSV_PATH = os.path.join(DATA_DIR, "owid-covid-data.csv")

def download_data(url: str = OWID_URL, dest: str = CSV_PATH) -> str:
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    print(f"Downloading data from {url} ...")
    df = pd.read_csv(url)
    df.to_csv(dest, index=False)
    print(f"Saved to {dest} with {len(df):,} rows.")
    return dest

def load_data(csv_path: str = CSV_PATH) -> pd.DataFrame:
    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            f"Data file not found at {csv_path}. Run with --download first or place the CSV there."
        )
    df = pd.read_csv(csv_path)
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df = df[df["iso_code"].str.len() == 3]


    numeric_cols = [
        "total_cases", "new_cases",
        "total_deaths", "new_deaths",
        "total_vaccinations", "new_vaccinations",
        "people_vaccinated", "people_fully_vaccinated",
        "population"
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")


    df = df.sort_values(["location", "date"])
    df[numeric_cols] = df.groupby("location")[numeric_cols].ffill()

    return df

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="OWID COVID-19 data utilities")
    parser.add_argument("--download", action="store_true", help="Download latest OWID CSV into ./data")
    args = parser.parse_args()

    if args.download:
        download_data()
    else:
        print("Nothing to do. Use --download to fetch the dataset.")
