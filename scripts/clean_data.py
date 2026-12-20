
import pandas as pd
import os

raw = "data/raw"
processed = "data/processed"

os.makedirs(processed, exist_ok=True)

# 1. NAV History Cleaning

nav_df = pd.read_csv(f"{raw}/02_nav_history.csv")

nav_df["date"] = pd.to_datetime(
    nav_df["date"], errors="coerce"
)

nav_df["nav"] = pd.to_numeric(
    nav_df["nav"], errors="coerce"
)

nav_df = nav_df.dropna(subset=["amfi_code", "date"])

nav_df = nav_df.sort_values(["amfi_code", "date"])

nav_df = nav_df.drop_duplicates(
    subset=["amfi_code", "date"]
)

nav_df.loc[nav_df["nav"] <= 0, "nav"] = pd.NA

nav_df["nav"] = nav_df.groupby(
    "amfi_code"
)["nav"].ffill()

nav_df = nav_df.dropna(subset=["nav"])

nav_df.to_csv(
    f"{processed}/02_nav_history_cleaned.csv",
    index=False
)

print("\nNAV History Cleaning Completed!")
print("Total Records:", len(nav_df))
print("Missing NAV:", nav_df["nav"].isna().sum())
print("Invalid NAV:", (nav_df["nav"] <= 0).sum())


# 2. Investor Transactions Cleaning

txn_df = pd.read_csv(f"{raw}/08_investor_transactions.csv")

txn_df["transaction_date"] = pd.to_datetime(
    txn_df["transaction_date"], errors="coerce"
)

txn_df = txn_df.dropna(subset=["transaction_date"])

txn_df["transaction_type"] = (
    txn_df["transaction_type"].astype(str).str.strip().str.upper()
)

txn_df["transaction_type"] = txn_df["transaction_type"].replace({
    "SIP": "SIP",
    "LUMPSUM": "Lumpsum",
    "REDEMPTION": "Redemption"
})

valid_types = ["SIP", "Lumpsum", "Redemption"]

txn_df = txn_df[
    txn_df["transaction_type"].isin(valid_types)
]

txn_df["amount_inr"] = pd.to_numeric(
    txn_df["amount_inr"], errors="coerce"
)

txn_df = txn_df[txn_df["amount_inr"] > 0]

txn_df["kyc_status"] = (
    txn_df["kyc_status"].astype(str).str.strip().str.title()
)

valid_kyc = ["Verified", "Pending", "Rejected"]

print("\nKYC Status Values:")
print(txn_df["kyc_status"].value_counts())

print("\nInvalid KYC Values:")
print(
    txn_df[
        ~txn_df["kyc_status"].isin(valid_kyc)
    ]["kyc_status"].unique()
)

txn_df.to_csv(
    f"{processed}/08_investor_transactions_cleaned.csv",
    index=False
)

print("\nInvestor Transactions Cleaning Completed!")
print("Total Records:", len(txn_df))
print("Invalid Amounts:", (txn_df["amount_inr"] <= 0).sum())

print("\nDay 2 Cleaning Steps Completed!")

# 3. Scheme Performance Cleaning

perf_df = pd.read_csv(f"{raw}/07_scheme_performance.csv")

# Convert return and performance columns to numeric
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

for col in numeric_columns:
    perf_df[col] = pd.to_numeric(
        perf_df[col], errors="coerce"
    )

# Check missing numeric values
print("\nMissing Numeric Values:")
print(perf_df[numeric_columns].isna().sum())

# Expense ratio validation (0.1% to 2.5%)
perf_df["expense_ratio_valid"] = (
    perf_df["expense_ratio_pct"].between(0.1, 2.5)
)

print("\nInvalid Expense Ratios:")
print(
    perf_df[
        ~perf_df["expense_ratio_valid"]
    ][["scheme_name", "expense_ratio_pct"]]
)

# Flag unusual returns
perf_df["return_anomaly"] = (
    (perf_df["return_1yr_pct"] > 100) |
    (perf_df["return_1yr_pct"] < -100) |
    (perf_df["return_3yr_pct"] > 100) |
    (perf_df["return_3yr_pct"] < -100) |
    (perf_df["return_5yr_pct"] > 100) |
    (perf_df["return_5yr_pct"] < -100)
)

print("\nReturn Anomalies:")
print(perf_df["return_anomaly"].sum())

perf_df.to_csv(
    f"{processed}/07_scheme_performance_cleaned.csv",
    index=False
)

print("\nScheme Performance Cleaning Completed!")
print("Total Records:", len(perf_df))

# 4. Clean remaining datasets

remaining_files = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in remaining_files:

    df = pd.read_csv(f"{raw}/{file}")

    # Remove exact duplicate rows
    df = df.drop_duplicates()

    # Convert date columns
    for col in df.columns:
        if "date" in col.lower() or col.lower() == "month":
            df[col] = pd.to_datetime(
                df[col], errors="coerce"
            )

    # Save cleaned dataset
    output_name = file.replace(
        ".csv", "_cleaned.csv"
    )

    df.to_csv(
        f"{processed}/{output_name}",
        index=False
    )

    print(f"\nCleaned: {file}")
    print("Remaining Records:", len(df))

print("\nAll 10 datasets processed successfully!")
