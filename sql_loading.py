
import pandas as pd
import sqlite3

funds = pd.read_csv("data/processed/fund_master_clean.csv")
nav = pd.read_csv("data/processed/nav_history_clean.csv")
live_nav = pd.read_csv("data/raw/all_funds_nav.csv")

conn = sqlite3.connect("data/processed/mutual_fund.db")

funds.to_sql("fund_master", conn, if_exists="replace", index=False)
nav.to_sql("nav_history", conn, if_exists="replace", index=False)
live_nav.to_sql("live_nav_history", conn, if_exists="replace", index=False)

print("Data Loaded Successfully!")

print("Fund Master:", pd.read_sql("SELECT COUNT(*) FROM fund_master", conn))
print("NAV History:", pd.read_sql("SELECT COUNT(*) FROM nav_history", conn))
print("Live NAV History:", pd.read_sql("SELECT COUNT(*) FROM live_nav_history", conn))

conn.close()
