
import pandas as pd

df = pd.read_csv("reports/monthly_nav_analysis.csv")

df = df.sort_values(["fund_name", "Month"])

df["Monthly Return (%)"] = (
    df.groupby("fund_name")["nav"]
    .pct_change() * 100
)

df["Monthly Return (%)"] = df["Monthly Return (%)"].round(2)

print("\nMonthly Return Analysis:")
print(df.head(15))

df.to_csv(
    "reports/monthly_return_analysis.csv",
    index=False
)

print("\nMonthly Return Report Saved Successfully!")
