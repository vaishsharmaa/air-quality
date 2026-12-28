import pandas as pd

df = pd.read_csv("data/city_day_clean.csv", parse_dates=["Date"])

# 1. Types and missing values
print(df.dtypes)
print(df.isna().sum())

# 2. AQI should have no missing values after cleaning
assert df["AQI"].isna().sum() == 0, "AQI still has missing values"

# 3. No duplicate city-date rows
dupes = df.duplicated(subset=["City", "Date"]).sum()
print("Duplicate city-date rows:", dupes)

# 4. Odd values: the official AQI scale is 0-500
print("AQI above 500:", (df["AQI"] > 500).sum())
print("Negative PM values:", (df["PM2.5"] < 0).sum(), (df["PM10"] < 0).sum())

# 5. PM10 should normally be at least PM2.5
both = df.dropna(subset=["PM2.5", "PM10"])
print("Rows where PM2.5 > PM10:", (both["PM2.5"] > both["PM10"]).sum(), "of", len(both))

# 6. Per-city summary
print(df.groupby("City")["AQI"].agg(["count", "mean", "median", "max"]).round(1)
      .sort_values("mean", ascending=False))
