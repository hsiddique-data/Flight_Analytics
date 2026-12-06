from pathlib import Path
import webbrowser

# ==========================================
# Project Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

chart_folder = project_root / "insights_charts"

dashboard = chart_folder / "dashboard.html"

# ==========================================
# HTML
# ==========================================

html = """

<!DOCTYPE html>

<html>

<head>

<title>Flight Analytics Dashboard</title>

<style>

body{

font-family:Arial;

background:#f5f5f5;

text-align:center;

}

iframe{

width:95%;

height:650px;

border:2px solid black;

margin:20px;

}

h1{

background:#1f77b4;

color:white;

padding:20px;

}

</style>

</head>

<body>

<h1>Flight Analytics Dashboard</h1>

<iframe src="chart01_country.html"></iframe>

<iframe src="chart02_ground.html"></iframe>

<iframe src="chart03_altitude.html"></iframe>

<iframe src="chart04_fastest_aircraft.html"></iframe>

<iframe src="chart05_highest_aircraft.html"></iframe>

<iframe src="chart06_live_map.html"></iframe>

<iframe src="chart07_vertical_rate.html"></iframe>

<iframe src="chart08_speed_vs_altitude.html"></iframe>

<iframe src="chart09_average_speed.html"></iframe>

<iframe src="chart10_avg_altitude.html"></iframe>

<iframe src="chart11_speed_distribution.html"></iframe>

<iframe src="chart12_active_callsigns.html"></iframe>

</body>

</html>

"""

# ==========================================
# Save Dashboard
# ==========================================

with open(dashboard,"w",encoding="utf-8") as file:

    file.write(html)

print("✅ Dashboard Created!")

webbrowser.open(str(dashboard))