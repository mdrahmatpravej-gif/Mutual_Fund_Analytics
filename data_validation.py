
import pandas as pd

funds = pd.read_csv("data/raw/01_fund_master.csv")
nav = pd.read_csv("data/raw/02_nav_history.csv")

print("Fund Master Shape:", funds.shape)
print("NAV History Shape:", nav.shape)

print("\nFund Master Missing Values:")
print(funds.isnull().sum())

print("\nNAV History Missing Values:")
print(nav.isnull().sum())

print("\nDuplicate Funds:", funds.duplicated().sum())
print("Duplicate NAV Records:", nav.duplicated().sum())

print("\nNAV Data Summary:")
print(nav["nav"].describe())

print("\nDate Range:")
print(nav["date"].min(), "to", nav["date"].max())
