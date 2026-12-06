import pandas as pd
import numpy as np

# 1. Load the cleaned daily data
daily = pd.read_csv(r"C:\Major_Project\AQI\daily_clean.csv", parse_dates=["date"])

print(daily.shape)

# 2. AQI scale points and CPCB breakpoints (concentration at each AQI point)
aqi_points = [0, 50, 100, 200, 300, 400, 500]

breakpoints = {
    "pm25": [0, 30, 60, 90, 120, 250, 380],
    "pm10": [0, 50, 100, 250, 350, 430, 510],
    "no2":  [0, 40, 80, 180, 280, 400, 520],
    "so2":  [0, 40, 80, 380, 800, 1600, 2000],
    "co":   [0, 1, 2, 10, 17, 34, 50],        # mg/m3
    "o3":   [0, 50, 100, 168, 208, 748, 1000],
    "nh3":  [0, 200, 400, 800, 1200, 1800, 2400],
}

# 3. Sub-index for each pollutant (NaN stays NaN)
for p, xp in breakpoints.items():
    values = daily[p].astype("float64")
    si = np.interp(values, xp, aqi_points)
    daily["si_" + p] = np.where(values.isna(), np.nan, si)

si_cols = ["si_" + p for p in breakpoints]
sub = daily[si_cols]

# 4. Validity rule: at least 3 pollutants, and PM2.5 or PM10 must be present
valid = (sub.notna().sum(axis=1) >= 3) & (sub["si_pm25"].notna() | sub["si_pm10"].notna())

# 5. AQI = highest sub-index; main pollutant = the one that gave it
daily["aqi"] = sub.max(axis=1).where(valid).round()
daily["main_pollutant"] = (sub.fillna(-1).idxmax(axis=1)
                              .str.replace("si_", "", regex=False)
                              .where(valid))

# 6. AQI category
daily["aqi_category"] = pd.cut(
    daily["aqi"], bins=[-1, 50, 100, 200, 300, 400, 500],
    labels=["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"])

# 7. Date helper columns for the dashboard
daily["month_num"] = daily["date"].dt.month
daily["month"] = daily["date"].dt.strftime("%b")
daily["season"] = daily["month_num"].map(
    {12: "Winter", 1: "Winter", 2: "Winter",
     3: "Summer", 4: "Summer", 5: "Summer",
     6: "Monsoon", 7: "Monsoon", 8: "Monsoon", 9: "Monsoon",
     10: "Post-monsoon", 11: "Post-monsoon"})

# 8. Drop sub-index columns and save
daily = daily.drop(columns=si_cols)
daily.to_csv("aqi_final.csv", index=False)

# 9. Quick checks
print(daily["aqi"].describe())
print(daily["aqi_category"].value_counts())
print(daily["main_pollutant"].value_counts())
print(daily["aqi"].isna().mean().round(3), "share of days without a valid AQI")