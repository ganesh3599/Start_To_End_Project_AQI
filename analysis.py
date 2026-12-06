import pandas as pd

df = pd.read_csv(r"C:\Major_Project\AQI\aqi_final.csv", parse_dates=["date"])
df = df.dropna(subset=["aqi"])          # keep only days with a valid AQI
print(df.shape)

cat_order = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
season_order = ["Winter", "Summer", "Monsoon", "Post-monsoon"]


#1. Top 10 most and least polluted cities
# Only count cities with enough data (at least 100 valid station-days)

print("Top 10 most and least polluted cities")
city_stats = (df.groupby("city")["aqi"]
                .agg(avg_aqi="mean", days="count")
                .query("days >= 100")
                .round(1))

print("Most polluted:")
print(city_stats.sort_values("avg_aqi", ascending=False).head(10))

print("Least polluted:")
print(city_stats.sort_values("avg_aqi").head(10))

#2. Monthly and seasonal AQI trends
print("Monthly and seasonal AQI trends")
monthly = df.groupby("month")["aqi"].mean().reindex(month_order).round(1)
print(monthly)

seasonal = df.groupby("season")["aqi"].mean().reindex(season_order).round(1)
print(seasonal)

# All-India daily trend (useful for a line chart later)
daily_trend = df.groupby("date")["aqi"].mean().round(1)
print(daily_trend.head())

#3. Share of days in each category, by state
print("Share of days in each category, by state")
state_share = (pd.crosstab(df["state"], df["aqi_category"], normalize="index") * 100).round(1)
state_share = state_share[cat_order]          # columns in AQI order

print(state_share.sort_values("Good", ascending=False))

#4. Most common main pollutant, by city
print("Most common main pollutant, by city")
city_poll = pd.crosstab(df["city"], df["main_pollutant"])

top_poll = pd.DataFrame({
    "main_pollutant": city_poll.idxmax(axis=1),
    "share_pct": (city_poll.max(axis=1) / city_poll.sum(axis=1) * 100).round(1),
    "days": city_poll.sum(axis=1)
}).query("days >= 100")

print(top_poll.sort_values("days", ascending=False).head(20))
print(top_poll["main_pollutant"].value_counts())   # how many cities per pollutant

#5. Delhi vs Mumbai
print("Delhi vs Mumbai")

cities = ["Delhi", "Mumbai"]                  # change to any cities you like
cmp = df[df["city"].isin(cities)]

# Overall stats
print(cmp.groupby("city")["aqi"].agg(["mean", "median", "max"]).round(1))

# Monthly AQI side by side
print(cmp.pivot_table(index="month", columns="city", values="aqi", aggfunc="mean")
         .reindex(month_order).round(1))

# Category share
print((pd.crosstab(cmp["city"], cmp["aqi_category"], normalize="index") * 100)
        [cat_order].round(1))

# Main pollutant share
print((pd.crosstab(cmp["city"], cmp["main_pollutant"], normalize="index") * 100).round(1))