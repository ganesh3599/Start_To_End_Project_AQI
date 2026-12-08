import pandas as pd
df = pd.read_csv("C:\\Major_Project\\AQI\\aqi_final.csv", parse_dates=["date"])

order = {"Good": 1, "Satisfactory": 2, "Moderate": 3, "Poor": 4, "Very Poor": 5, "Severe": 6}
df["category_order"] = df["aqi_category"].map(order)

df.to_csv("C:\\Major_Project\\AQI\\aqi_dashboard.csv", index=False)