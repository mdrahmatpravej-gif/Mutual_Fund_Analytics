
import pandas as pd
import sqlite3

DB = "bluestock_mf.db"

conn = sqlite3.connect(DB)

# Enable foreign keys
conn.execute("PRAGMA foreign_keys = ON")

# Remove old tables
conn.executescript("""
DROP TABLE IF EXISTS fact_nav;
DROP TABLE IF EXISTS fact_transactions;
DROP TABLE IF EXISTS fact_performance;
DROP TABLE IF EXISTS fact_aum;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_fund;
""")

# Create star schema
with open("sql/schema.sql", "r") as file:
    schema = file.read()

conn.executescript(schema)

# Load Fund Dimension
fund = pd.read_csv(
    "data/processed/01_fund_master_cleaned.csv"
)

fund.to_sql(
    "dim_fund",
    conn,
    if_exists="append",
    index=False
)

# Prepare all dates
nav = pd.read_csv(
    "data/processed/02_nav_history_cleaned.csv"
)

txn = pd.read_csv(
    "data/processed/08_investor_transactions_cleaned.csv"
)

aum = pd.read_csv(
    "data/processed/03_aum_by_fund_house_cleaned.csv"
)

all_dates = pd.concat([
    pd.to_datetime(nav["date"]),
    pd.to_datetime(txn["transaction_date"]),
    pd.to_datetime(aum["date"])
]).dropna().drop_duplicates().sort_values()

date_df = pd.DataFrame({
    "full_date": all_dates.dt.strftime("%Y-%m-%d")
})

date_df["date_id"] = (
    pd.to_datetime(date_df["full_date"]).dt.strftime("%Y%m%d").astype(int)
)

date_df["year"] = pd.to_datetime(date_df["full_date"]).dt.year
date_df["month"] = pd.to_datetime(date_df["full_date"]).dt.month
date_df["month_name"] = pd.to_datetime(date_df["full_date"]).dt.month_name()
date_df["quarter"] = pd.to_datetime(date_df["full_date"]).dt.quarter

date_df = date_df[
    ["date_id", "full_date", "year", "month", "month_name", "quarter"]
]

date_df.to_sql(
    "dim_date",
    conn,
    if_exists="append",
    index=False
)

# Create date lookup
date_lookup = dict(zip(date_df["full_date"], date_df["date_id"]))

# Load NAV Fact
nav["date_id"] = pd.to_datetime(
    nav["date"]
).dt.strftime("%Y-%m-%d").map(date_lookup)

nav = nav.rename(columns={"date": "full_date"})

nav[["amfi_code", "date_id", "nav"]].to_sql(
    "fact_nav", conn, if_exists="append", index=False
)

# Load Transactions Fact
txn["date_id"] = pd.to_datetime(
    txn["transaction_date"]
).dt.strftime("%Y-%m-%d").map(date_lookup)

txn[[
    "investor_id", "amfi_code", "date_id",
    "transaction_type", "amount_inr",
    "state", "city", "kyc_status"
]].to_sql(
    "fact_transactions", conn, if_exists="append", index=False
)

# Load Performance Fact
perf = pd.read_csv(
    "data/processed/07_scheme_performance_cleaned.csv"
)

perf[[
    "amfi_code", "return_1yr_pct",
    "return_3yr_pct", "return_5yr_pct",
    "expense_ratio_pct", "sharpe_ratio"
]].to_sql(
    "fact_performance", conn, if_exists="append", index=False
)

# Load AUM Fact
aum["date_id"] = pd.to_datetime(
    aum["date"]
).dt.strftime("%Y-%m-%d").map(date_lookup)

aum[[
    "fund_house", "date_id",
    "aum_crore", "num_schemes"
]].to_sql(
    "fact_aum", conn, if_exists="append", index=False
)

# Verify row counts
tables = [
    "dim_fund", "dim_date", "fact_nav",
    "fact_transactions", "fact_performance", "fact_aum"
]

print("\nDATABASE LOADING REPORT")

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} records")

conn.commit()
conn.close()

print("\nStar Schema Database Created Successfully!")
