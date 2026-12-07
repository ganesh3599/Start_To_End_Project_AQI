# India Air Quality (AQI) Analysis 2025: Python + Power BI

An end-to-end data project: clean 18.8 million rows of raw CPCB air-quality sensor data with Python, calculate the Indian AQI, answer analytical questions with pandas, and present the results in an interactive Power BI dashboard.

---

## Project Overview

| | |
|---|---|
| **Goal** | Understand how air quality varies across Indian cities, states and seasons in 2025 |
| **Data** | Station-level readings every 15 minutes, 1 Jan to 31 Dec 2025 |
| **Coverage** | 32 states, 291 cities, 560 monitoring stations |
| **Raw size** | 18,838,322 rows x 29 columns (about 4.1 GB in memory) |
| **Tools** | Python (pandas, NumPy), Power BI Desktop, DAX |

---

## Repository Contents

| File | Description |
|---|---|
| `main.py` / `Newmain.py` | Python scripts for loading and cleaning the raw data |
| `analysis.py` | pandas analysis answering the project questions |
| `dashboard,py` | Script that prepares the final dashboard file |
| `daily_clean.csv` | Cleaned data, aggregated to daily averages per station |
| `aqi_final.csv` | Daily data with AQI, category, main pollutant, month and season |
| `aqi_dashboard.csv` | Final file loaded into Power BI (adds a category sort column) |
| `Data.xlsx` | Supporting data file |
| `Dashboard.pbix` | The Power BI dashboard |
| `AQI_Theme.json` | Custom Power BI theme (AQI color scale) |
| `Recording.mp4` | Screen recording of the dashboard |
| `Screenshot ... .png` | Dashboard screenshots |

---

## Workflow

### 1. Data cleaning (Python)
- Parsed timestamps (all 18.8M valid) and removed the mislabelled `+00:00` timezone, since the data runs 00:00 to 23:45 local time.
- Checked for duplicates (none found).
- Reduced memory by converting numeric columns to `float32` and text columns to `category`.
- Dropped columns that were mostly empty (for example O Xylene 100% missing, VWS 90%, Xylene 84%, BP 65%).
- Kept pollutants used for AQI: **PM2.5, PM10, NO2, SO2, CO, Ozone, NH3**, plus NO, NOx, temperature, humidity and wind speed.
- Set impossible values (negative or extreme spikes) to missing.
- Aggregated to **daily averages per station**, requiring at least 75% of readings in a day (72 of 96). This cut the data to about 200K rows, small enough for Power BI.

### 2. AQI calculation (Indian CPCB method)
1. Each pollutant gets a **sub-index** (0-500) by interpolating its concentration against the CPCB breakpoint table.
2. The day's **AQI is the highest sub-index**, and that pollutant is the **main pollutant**.
3. AQI is valid only if **at least 3 pollutants** are present and **one is PM2.5 or PM10**.
4. AQI is mapped to a category: Good, Satisfactory, Moderate, Poor, Very Poor, Severe.
5. Helper columns added: month, month number, season.

Result: 152,670 station-days with a valid AQI. Median AQI is 87, mean 108.

### 3. Analysis (pandas)
- Top 10 most and least polluted cities
- Monthly and seasonal AQI trends
- Share of days in each AQI category by state
- Most common main pollutant by city
- Delhi vs Mumbai comparison

### 4. Dashboard (Power BI)
- **Page 1, Overview:** KPI cards, daily AQI trend, monthly AQI, category donut, slicers
- **Page 2, Cities and states:** top 10 and bottom 10 cities, map, category share by state, detail table
- **Page 3, Pollutants and comparison:** main pollutant breakdown and city comparison

Key DAX measures: `Avg AQI`, `Valid Days`, `Max AQI`, `Poor or Worse %`, `Good or Satisfactory %`, `Worst City`, `Cleanest City`, `AQI Color`.

---

## Key Findings

- **Most polluted cities:** Gurugram (220.0), Charkhi Dadri (218.4), Delhi (204.9), Byrnihat (202.7), Ghaziabad (193.0). Nine of the top ten are in Delhi-NCR.
- **Cleanest cities:** Tirunelveli (34.7), Madikeri (36.7), Palkalaiperur (38.4), Chikkamagaluru (42.7), Ramanathapuram (43.0), mostly in southern India.
- **Seasonality:** Winter is the worst season (AQI 147.9) and the monsoon is the best (64.5). December is the worst month (169.8) and July the best (58.4).
- **Main pollutant:** PM10 is the main pollutant on about 62% of valid days and PM2.5 on about 25%.
- **Category mix:** most station-days are Satisfactory or Moderate, and about 5% are Poor or worse.

---

## Assumptions and Limitations

- **CO and O3** officially use 8-hour averages. This project uses daily averages, a common simplification.
- The data covers **2025 only**, so year-over-year trends are not possible.
- Station coverage varies by city and month. Rankings only include cities with at least **100 valid station-days**, and low-coverage cities should be read with caution.
- About a quarter of station-days have no valid AQI because of sensor gaps.
- Upper breakpoint values were set by the author, and values above them are capped at 500.

---

## How to Run

1. Install the requirements:
   ```bash
   pip install pandas numpy
   ```
2. Place the raw dataset in the project folder and update the file path in the cleaning script.
3. Run the scripts in order:
   ```bash
   python main.py        # clean raw data and create daily_clean.csv
   python analysis.py    # AQI calculation and analysis
   ```
4. Open `Dashboard.pbix` in Power BI Desktop. To rebuild it from scratch, load `aqi_dashboard.csv`, set sorting (`month` by `month_num`, `aqi_category` by `category_order`), and import `AQI_Theme.json` via **View > Themes > Browse for themes**.

> The raw dataset (about 18.8M rows) is too large for GitHub, so only the cleaned outputs are included.

---

## Author

**Ganesh** ([@ganesh3599](https://github.com/ganesh3599))
