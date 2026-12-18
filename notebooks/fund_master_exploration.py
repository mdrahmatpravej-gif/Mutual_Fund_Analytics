import sqlite3
import pandas as pd

conn = sqlite3.connect("data/processed/mutual_fund.db")

df = pd.read_sql("SELECT * FROM fund_master", conn)

print("Total Records:", len(df))
print("\nColumns:")
print(df.columns.tolist())

for col in df.columns:
    if any(word in col.lower() for word in ["house", "category", "sub_category", "risk"]):
        print(f"\nUnique values in {col}:")
        print(df[col].unique())

print("\nFirst 5 Records:")
print(df.head())

conn.close()