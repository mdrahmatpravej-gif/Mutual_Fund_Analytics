import pandas as pd

df = pd.read_csv("data/raw/all_funds_nav.csv")

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values("date")

results = []

for fund in df["fund_name"].unique():

    fund_data = df[df["fund_name"] == fund]

    first_nav = fund_data.iloc[0]["nav"]
    latest_nav = fund_data.iloc[-1]["nav"]

    total_return = ((latest_nav - first_nav) / first_nav) * 100

    results.append({
        "Fund Name": fund,
        "First NAV": first_nav,
        "Latest NAV": latest_nav,
        "Total Return (%)": round(total_return, 2)
    })

performance = pd.DataFrame(results)

print("\nFund Performance Analysis:")
print(performance)

performance.to_csv(
    "reports/fund_performance.csv",
    index=False
)

print("\nPerformance Report Saved Successfully!")