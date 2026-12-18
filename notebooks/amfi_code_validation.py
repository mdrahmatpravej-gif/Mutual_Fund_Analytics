
import sqlite3
import pandas as pd
import os

conn = sqlite3.connect("data/processed/mutual_fund.db")

funds = pd.read_sql("SELECT amfi_code FROM fund_master", conn)
nav = pd.read_sql("SELECT DISTINCT amfi_code FROM nav_history", conn)

fund_codes = set(pd.to_numeric(funds["amfi_code"], errors="coerce").dropna())
nav_codes = set(pd.to_numeric(nav["amfi_code"], errors="coerce").dropna())

missing_codes = fund_codes - nav_codes
valid_codes = fund_codes & nav_codes

print("Total Fund Master Codes:", len(fund_codes))
print("Codes Found in NAV History:", len(valid_codes))
print("Missing AMFI Codes:", len(missing_codes))
print("Missing Codes:", missing_codes)

summary = f"""
DATA QUALITY SUMMARY

Total Fund Master Codes: {len(fund_codes)}
Codes Found in NAV History: {len(valid_codes)}
Missing AMFI Codes: {len(missing_codes)}

Missing Codes: {sorted(missing_codes)}
"""

os.makedirs("reports", exist_ok=True)

with open("reports/data_quality_summary.txt", "w") as file:
    file.write(summary)

print("\nData quality summary saved successfully!")

conn.close()
