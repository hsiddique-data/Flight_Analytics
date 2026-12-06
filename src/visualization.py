import pandas as pd
import mysql.connector
import plotly.express as px
from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

project_root = Path(__file__).resolve().parent.parent

chart_folder = project_root / "insights_charts"

chart_folder.mkdir(parents=True, exist_ok=True)

# ==========================================
# Connect MySQL
# ==========================================

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="siddique@1234",
    database="flight_analytics"
)

# ==========================================
# Load Database
# ==========================================

query = "SELECT * FROM flight_data"

df = pd.read_sql(query, connection)

connection.close()

print("✅ Database Loaded Successfully!")

print(df.head())

# ==========================================
# Chart 1
# Flights by Country
# ==========================================

country = (
    df["origin_country"]
    .value_counts()
    .head(10)
    .reset_index()
)

country.columns = ["Country", "Flights"]

fig1 = px.bar(
    country,
    x="Country",
    y="Flights",
    title="Top 10 Countries by Flights"
)

fig1.write_html(chart_folder / "chart01_country.html")
fig1.write_image(chart_folder / "chart01_country.png")

print("✅ Chart 1 Saved")

# ==========================================
# Chart 2
# On Ground
# ==========================================

ground = (
    df["on_ground"]
    .value_counts()
    .reset_index()
)

ground.columns = ["Status", "Flights"]

ground["Status"] = ground["Status"].replace(
    {
        True: "On Ground",
        False: "Airborne"
    }
)

fig2 = px.pie(
    ground,
    names="Status",
    values="Flights",
    title="Airborne vs On Ground"
)

fig2.write_html(chart_folder / "chart02_ground.html")
fig2.write_image(chart_folder / "chart02_ground.png")

print("✅ Chart 2 Saved")

# ==========================================
# Chart 3
# Altitude
# ==========================================

fig3 = px.histogram(
    df,
    x="baro_altitude",
    nbins=40,
    title="Altitude Distribution"
)

fig3.write_html(chart_folder / "chart03_altitude.html")
fig3.write_image(chart_folder / "chart03_altitude.png")

print("✅ Chart 3 Saved")

# ==========================================
# Dashboard
# ==========================================

fig1.show()
fig2.show()
fig3.show()

# ==========================================
# Chart 4
# Top 10 Fastest Aircraft
# ==========================================

speed = (
    df[["callsign", "velocity"]]
    .dropna()
    .sort_values("velocity", ascending=False)
    .head(10)
)

fig4 = px.bar(
    speed,
    x="callsign",
    y="velocity",
    title="Top 10 Fastest Aircraft",
    color="velocity"
)

fig4.write_html(chart_folder / "chart04_fastest_aircraft.html")
fig4.write_image(chart_folder / "chart04_fastest_aircraft.png")

print("✅ Chart 4 Saved")

fig4.show()

# ==========================================
# Chart 5
# Highest Flying Aircraft
# ==========================================

altitude = (
    df[["callsign", "baro_altitude"]]
    .dropna()
    .sort_values("baro_altitude", ascending=False)
    .head(10)
)

fig5 = px.bar(
    altitude,
    x="callsign",
    y="baro_altitude",
    title="Top 10 Highest Aircraft",
    color="baro_altitude"
)

fig5.write_html(chart_folder / "chart05_highest_aircraft.html")
fig5.write_image(chart_folder / "chart05_highest_aircraft.png")

print("✅ Chart 5 Saved")

fig5.show()

# ==========================================
# Chart 6
# Flight Map
# ==========================================

map_df = df.dropna(subset=["latitude", "longitude"])

fig6 = px.scatter_geo(
    map_df,
    lat="latitude",
    lon="longitude",
    hover_name="callsign",
    color="origin_country",
    title="Live Flight Locations"
)

fig6.write_html(chart_folder / "chart06_live_map.html")
fig6.write_image(chart_folder / "chart06_live_map.png")

print("✅ Chart 6 Saved")

fig6.show()

# ==========================================
# Chart 7
# Vertical Speed
# ==========================================

vertical = (
    df[["callsign", "vertical_rate"]]
    .dropna()
    .sort_values("vertical_rate", ascending=False)
    .head(10)
)

fig7 = px.bar(
    vertical,
    x="callsign",
    y="vertical_rate",
    title="Top 10 Vertical Climb Rate",
    color="vertical_rate"
)

fig7.write_html(chart_folder / "chart07_vertical_rate.html")
fig7.write_image(chart_folder / "chart07_vertical_rate.png")

print("✅ Chart 7 Saved")

fig7.show()

# ==========================================
# Chart 8
# Speed vs Altitude
# ==========================================

scatter = df.dropna(subset=["velocity", "baro_altitude"])

fig8 = px.scatter(
    scatter,
    x="velocity",
    y="baro_altitude",
    color="origin_country",
    hover_name="callsign",
    title="Speed vs Altitude"
)

fig8.write_html(chart_folder / "chart08_speed_vs_altitude.html")
fig8.write_image(chart_folder / "chart08_speed_vs_altitude.png")

print("✅ Chart 8 Saved")

fig8.show()

# ==========================================
# Chart 9
# Average Speed
# ==========================================

avg_speed = (
    df.groupby("origin_country")["velocity"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig9 = px.bar(
    avg_speed,
    x="origin_country",
    y="velocity",
    title="Top Countries by Average Aircraft Speed",
    color="velocity"
)

fig9.write_html(chart_folder / "chart09_average_speed.html")
fig9.write_image(chart_folder / "chart09_average_speed.png")

print("✅ Chart 9 Saved")

fig9.show()

# ==========================================
# Chart 10
# Average Altitude by Country
# ==========================================

avg_altitude = (
    df.groupby("origin_country")["baro_altitude"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig10 = px.bar(
    avg_altitude,
    x="origin_country",
    y="baro_altitude",
    title="Top Countries by Average Altitude",
    color="baro_altitude"
)

fig10.write_html(chart_folder / "chart10_avg_altitude.html")
fig10.write_image(chart_folder / "chart10_avg_altitude.png")

print("✅ Chart 10 Saved")

fig10.show()

# ==========================================
# Chart 11
# Speed Distribution
# ==========================================

fig11 = px.histogram(
    df,
    x="velocity",
    nbins=50,
    title="Aircraft Speed Distribution"
)

fig11.write_html(chart_folder / "chart11_speed_distribution.html")
fig11.write_image(chart_folder / "chart11_speed_distribution.png")

print("✅ Chart 11 Saved")

fig11.show()

# ==========================================
# Chart 12
# Active Aircraft
# ==========================================

active = (
    df["callsign"]
    .dropna()
    .replace("", pd.NA)
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

active.columns = ["Callsign", "Count"]

fig12 = px.bar(
    active,
    x="Callsign",
    y="Count",
    title="Top Active Aircraft Callsigns",
    color="Count"
)

fig12.write_html(chart_folder / "chart12_active_callsigns.html")
fig12.write_image(chart_folder / "chart12_active_callsigns.png")

print("✅ Chart 12 Saved")

fig12.show()

print("\n🎉 Dashboard Generated Successfully!")