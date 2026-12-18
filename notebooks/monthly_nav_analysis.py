
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/all_funds_nav.csv")

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values("date")

df["Month"] = df["date"].dt.to_period("M")

monthly_nav = df.groupby(
    ["fund_name", "Month"]
)["nav"].last().reset_index()

monthly_nav.to_csv(
    "reports/monthly_nav_analysis.csv",
    index=False
)

print("Monthly NAV Analysis:")
print(monthly_nav.head(10))

print("\nMonthly NAV Report Saved Successfully!")
