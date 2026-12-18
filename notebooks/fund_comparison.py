
import pandas as pd

performance = pd.read_csv("reports/fund_performance.csv")
risk = pd.read_csv("reports/fund_risk_analysis.csv")

comparison = pd.merge(
    performance,
    risk,
    on="Fund Name"
)

comparison["Risk Return Ratio"] = (
    comparison["Total Return (%)"] /
    comparison["Daily Volatility (%)"]
).round(2)

comparison = comparison.sort_values(
    by="Total Return (%)",
    ascending=False
)

print("\nMutual Fund Comparison:")
print(comparison)

comparison.to_csv(
    "reports/fund_comparison.csv",
    index=False
)

print("\nFund Comparison Report Saved Successfully!")
