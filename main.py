import pandas as pd

df = pd.read_csv(r'C:\Major_Project\AQI\cpcb-aqi-2025.csv')
#print(df.head(10))

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")

print(df["Timestamp"].min(), df["Timestamp"].max())
print(df["Timestamp"].isna().sum(), "bad timestamps")
print(df["State"].nunique(), "states |", df["City"].nunique(), "cities |", df["Station ID"].nunique(), "stations")
print(df.duplicated().sum(), "duplicate rows")
print((df.isna().mean() * 100).round(1).sort_values(ascending=False))   # % missing per column

keep = ["Station ID", "State", "City", "Station Name", "Timestamp",
        "PM2.5 (µg/m³)", "PM10 (µg/m³)", "NO2 (µg/m³)", "SO2 (µg/m³)",
        "CO (mg/m³)", "Ozone (µg/m³)", "NH3 (µg/m³)", "NO (µg/m³)", "NOx (ppb)",
        "AT (°C)", "RH (%)", "WS (m/s)"]
df = df[keep]

# Remove the UTC label without shifting the time
df["Timestamp"] = df["Timestamp"].dt.tz_localize(None)

# Rename columns to simple names
df.columns = ["station_id", "state", "city", "station_name", "timestamp",
              "pm25", "pm10", "no2", "so2", "co", "o3", "nh3", "no", "nox",
              "temp", "rh", "ws"]

# Impossible values -> NaN (negatives, and extreme spikes)
limits = {"pm25": 1000, "pm10": 1500, "no2": 500, "so2": 500, "co": 50,
          "o3": 500, "nh3": 500, "no": 500, "nox": 500,
          "temp": 55, "rh": 100, "ws": 50}
for col, upper in limits.items():
    df.loc[(df[col] < 0) | (df[col] > upper), col] = pd.NA

df["date"] = df["timestamp"].dt.normalize()

# Daily average per station, requiring >= 75% of the day's readings (72 of 96)
pollutants = ["pm25", "pm10", "no2", "so2", "co", "o3", "nh3", "no", "nox", "temp", "rh", "ws"]
g = df.groupby(["station_id", "state", "city", "station_name", "date"], observed=True)[pollutants]
daily = g.mean()
daily = daily.where(g.count() >= 72)   # too few readings -> NaN
daily = daily.reset_index()

print(daily.shape)
daily.to_csv("daily_clean.csv", index=False)