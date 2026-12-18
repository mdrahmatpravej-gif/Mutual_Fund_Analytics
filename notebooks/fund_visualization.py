
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("reports/fund_performance.csv")

df = df.sort_values(
    by="Total Return (%)",
    ascending=False
)

plt.figure(figsize=(10, 6))

plt.bar(
    df["Fund Name"],
    df["Total Return (%)"]
)

plt.title("Mutual Fund Performance Comparison")
plt.xlabel("Fund Name")
plt.ylabel("Total Return (%)")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("reports/fund_performance_comparison.png")

plt.close()

print("Performance Comparison Graph Saved Successfully!")
