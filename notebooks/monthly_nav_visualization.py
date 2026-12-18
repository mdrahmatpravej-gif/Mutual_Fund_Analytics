
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("reports/monthly_nav_analysis.csv")

for fund in df["fund_name"].unique():

    fund_data = df[df["fund_name"] == fund].copy()

    plt.figure(figsize=(10, 5))

    plt.plot(fund_data["Month"], fund_data["nav"])

    plt.title(fund + " Monthly NAV Trend")
    plt.xlabel("Month")
    plt.ylabel("Monthly NAV")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        f"reports/{fund.replace(' ', '_')}_monthly_trend.png"
    )

    plt.close()

print("All Monthly NAV Graphs Saved Successfully!")
