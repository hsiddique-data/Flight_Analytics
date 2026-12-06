import pandas as pd
import mysql.connector
from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

csv_file = project_root / "data" / "processed" / "flights.csv"

# ==========================================
# Connect MySQL
# ==========================================

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="siddique@1234",
    database="flight_analytics"
)

cursor = connection.cursor()

# ==========================================
# Read CSV
# ==========================================

df = pd.read_csv(csv_file)

# ==========================================
# Replace NaN with None
# ==========================================

df = df.where(pd.notnull(df), None)

# ==========================================
# Keep Only Required Columns
# ==========================================

df = df[
    [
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
        "geo_altitude",
        "squawk",
        "spi",
        "position_source"
    ]
]

# ==========================================
# SQL Query
# ==========================================

insert_query = """
INSERT IGNORE INTO flight_data (

    icao24,
    callsign,
    origin_country,
    time_position,
    last_contact,
    longitude,
    latitude,
    baro_altitude,
    on_ground,
    velocity,
    true_track,
    vertical_rate,
    geo_altitude,
    squawk,
    spi,
    position_source

)

VALUES (

    %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s

)
"""

# ==========================================
# Convert DataFrame to List
# ==========================================

# ==========================================
# Convert NaN to Python None
# ==========================================

rows = []

for row in df.itertuples(index=False, name=None):

    cleaned_row = tuple(
        None if pd.isna(value) else value
        for value in row
    )

    rows.append(cleaned_row)
# ==========================================
# Insert Data
# ==========================================

cursor.executemany(insert_query, rows)

connection.commit()

# ==========================================
# Output
# ==========================================

print("=" * 50)
print("MYSQL LOADING COMPLETED")
print("=" * 50)

print(f"\nRows Read From CSV      : {len(df)}")
print(f"New Rows Inserted       : {cursor.rowcount}")
print(f"Duplicate Rows Ignored  : {len(df) - cursor.rowcount}")

print("\n✅ Database Updated Successfully!")

cursor.close()
connection.close()