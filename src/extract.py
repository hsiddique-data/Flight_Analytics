import requests
import json
from pathlib import Path

# ==========================================
# OpenSky REST API
# ==========================================

API_URL = "https://opensky-network.org/api/states/all"

print("=" * 50)
print("DOWNLOADING LIVE FLIGHT DATA")
print("=" * 50)

try:

    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    data = response.json()

    # ==========================================
    # Create Project Paths
    # ==========================================

    project_root = Path(__file__).resolve().parent.parent

    raw_folder = project_root / "data" / "raw"

    raw_folder.mkdir(parents=True, exist_ok=True)

    output_file = raw_folder / "flights.json"

    # ==========================================
    # Save JSON
    # ==========================================

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\n✅ Live Flight Data Downloaded Successfully!")

    print(f"\nSaved File : {output_file}")

    print(f"\nTimestamp : {data['time']}")

    print(f"Total Flights : {len(data['states'])}")

except Exception as e:

    print("\n❌ Error")

    print(e)