# ✈️ Flight Analytics Dashboard

A Live Flight Analytics Dashboard built using **Python, OpenSky REST API, MySQL, Pandas, and Plotly**. This project automatically collects live flight data, processes it through an ETL pipeline, stores it in MySQL, and generates interactive dashboards with automated chart saving.

---

# 📌 Project Overview

This project demonstrates a complete **Data Analytics Workflow**:

- Live data collection from REST API
- ETL (Extract, Transform, Load) Pipeline
- MySQL Database Integration
- Duplicate Data Prevention
- Interactive Plotly Dashboard
- Automated Chart Generation
- One-Click Data Refresh

---

# 🚀 Technologies Used

- Python 3.x
- OpenSky Network REST API
- Pandas
- MySQL
- MySQL Connector
- Plotly
- Kaleido
- Requests

---

# 📂 Project Structure

```
Flight_Analytics/

│
├── data/
│   ├── raw/
│   │   └── flights.json
│   │
│   └── processed/
│       └── flights.csv
│
├── insights_charts/
│   ├── chart01_country.html
│   ├── chart01_country.png
│   ├── ...
│   ├── chart12_active_callsigns.html
│   ├── chart12_active_callsigns.png
│   └── dashboard.html
│
├── reports/
│   └── Flight_Analytics_EDA_Report.docx
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── visualization.py
│   ├── dashboard.py
│   ├── refresh_data.py
│   └── main.py
│
├── requirements.txt
├── README.md
└── screenshots/
```

---

# ⚙️ Workflow

```
OpenSky REST API
        │
        ▼
Extract (JSON)
        │
        ▼
Transform (CSV)
        │
        ▼
Load into MySQL
        │
        ▼
Generate 12 Plotly Charts
        │
        ▼
Create Dashboard
        │
        ▼
Save Charts Automatically
```

---

# 📊 Dashboard Features

The dashboard automatically generates:

- Top Countries by Flights
- Airborne vs On Ground
- Altitude Distribution
- Fastest Aircraft
- Highest Flying Aircraft
- Live Flight Map
- Vertical Climb Rate
- Speed vs Altitude
- Average Aircraft Speed
- Average Altitude
- Speed Distribution
- Active Aircraft Callsigns

All charts are automatically saved as:

- HTML
- PNG

inside the **insights_charts** folder.

---

# 🗄️ Database Features

- MySQL Database Integration
- Incremental ETL
- Duplicate Record Prevention
- Automatic Data Loading
- Live Data Updates

---

# 🔄 One-Click Refresh

Running:

```bash
python src/refresh_data.py
```

automatically performs:

1. Extract Live Flight Data
2. Transform JSON → CSV
3. Load into MySQL
4. Ignore Duplicate Records
5. Generate Dashboard
6. Save All Charts

---

# ▶️ Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python src/main.py
```

---

# 📈 Skills Demonstrated

- REST API Integration
- ETL Pipeline Development
- Data Cleaning
- SQL Database Integration
- Data Visualization
- Interactive Dashboard Development
- Automation using Python
- File Management
- Business Intelligence

---

# 📷 Screenshots

### Dashboard

SEE THE SCREENSHORTS FOLDER

### Charts

SEE THE SCREENSHORTS FOLDER

### MySQL Database

SEE THE SCREENSHORTS FOLDER

---

# 🎯 Future Improvements

- Flight Delay Prediction
- Machine Learning Models
- Real-Time Streaming Dashboard
- Airport Analytics
- Weather Integration
- Aircraft Type Analysis

---

# 👨‍💻 Author

**SIDDIQUE H**

BCA Student | Data Analytics Enthusiast

Python • SQL • Power BI • Machine Learning • Data Visualization