
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("reports/monthly_return_analysis.csv")

for fund in df["fund_name"].unique():

    fund_data = df[df["fund_name"] == fund].copy()

    plt.figure(figsize=(10, 5))

    plt.plot(
        fund_data["Month"],
        fund_data["Monthly Return (%)"]
    )

    plt.axhline(y=0, linestyle="--")

    plt.title(fund + " Monthly Return Analysis")
    plt.xlabel("Month")
    plt.ylabel("Monthly Return (%)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(
        f"reports/{fund.replace(' ', '_')}_monthly_return.png"
    )

    plt.close()

print("All Monthly Return Graphs Saved Successfully!")
