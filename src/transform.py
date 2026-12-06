import json
import pandas as pd
from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

raw_file = project_root / "data" / "raw" / "flights.json"

processed_folder = project_root / "data" / "processed"

processed_folder.mkdir(parents=True, exist_ok=True)

csv_file = processed_folder / "flights.csv"

# ==========================================
# Load JSON
# ==========================================

print("=" * 50)
print("TRANSFORMING LIVE FLIGHT DATA")
print("=" * 50)

with open(raw_file, "r", encoding="utf-8") as file:
    data = json.load(file)

states = data["states"]

# ==========================================
# Column Names (OpenSky API)
# ==========================================

columns = [
    "icao24",
    "callsign",
    "origin_country",
    "time_position",
    "last_contact",
    "longitude",
    "latitude",
    "baro_altitude",
    "on_ground",
    "velocity",
    "true_track",
    "vertical_rate",
    "sensors",
    "geo_altitude",
    "squawk",
    "spi",
    "position_source"
]

df = pd.DataFrame(states, columns=columns)

# ==========================================
# Basic Cleaning
# ==========================================

df["callsign"] = df["callsign"].fillna("").str.strip()

df["origin_country"] = df["origin_country"].fillna("Unknown")

# ==========================================
# Save CSV
# ==========================================

df.to_csv(csv_file, index=False)

print(f"\nTotal Flights : {len(df)}")

print(f"\nSaved CSV : {csv_file}")

print("\nFirst Five Rows:\n")

print(df.head())