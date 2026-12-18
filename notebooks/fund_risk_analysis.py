
import pandas as pd
import numpy as np

df = pd.read_csv("data/raw/all_funds_nav.csv")

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(["fund_name", "date"])

results = []

for fund in df["fund_name"].unique():

    fund_data = df[df["fund_name"] == fund].copy()

    fund_data = fund_data.drop_duplicates(subset=["date"])

    fund_data["Daily Return"] = fund_data["nav"].pct_change()

    valid_returns = fund_data["Daily Return"].replace(
        [np.inf, -np.inf], np.nan
    ).dropna()

    volatility = valid_returns.std() * 100

    results.append({
        "Fund Name": fund,
        "Daily Volatility (%)": round(volatility, 4)
    })

risk = pd.DataFrame(results)

print("\nFund Risk Analysis:")
print(risk)

risk.to_csv("reports/fund_risk_analysis.csv", index=False)

print("\nRisk Analysis Report Saved Successfully!")

