
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/all_funds_nav.csv")

print("Data Loaded Successfully!")
print("Total Records:", len(df))

print("\nFirst 5 Records:")
print(df.head())

print("\nFund-wise NAV Records:")
print(df.groupby("fund_name").size())

print("\nMissing Values:")
print(df.isnull().sum())

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

for fund in df["fund_name"].unique():

    fund_data = df[df["fund_name"] == fund].copy()

    plt.figure(figsize=(10, 5))
    plt.plot(fund_data["date"], fund_data["nav"])

    plt.title(fund + " NAV Trend")
    plt.xlabel("Date")
    plt.ylabel("NAV")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(f"reports/{fund.replace(' ', '_')}_trend.png")
    plt.close()

print("All NAV trend graphs saved successfully!")

print("\nNAV Analysis Completed Successfully!")
