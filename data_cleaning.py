
import pandas as pd

funds = pd.read_csv("data/raw/01_fund_master.csv")
nav = pd.read_csv("data/raw/02_nav_history.csv")

funds = funds.drop_duplicates()
nav = nav.drop_duplicates()

funds = funds.dropna()
nav = nav.dropna()

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(["amfi_code", "date"])

funds.to_csv("data/processed/fund_master_clean.csv", index=False)
nav.to_csv("data/processed/nav_history_clean.csv", index=False)

print("Data Cleaning Completed!")
print("Clean Funds:", funds.shape)
print("Clean NAV:", nav.shape)
