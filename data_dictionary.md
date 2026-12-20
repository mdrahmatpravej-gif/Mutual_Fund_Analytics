
# Mutual Fund Analytics - Data Dictionary

## 1. dim_fund
| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme code |
| fund_house | TEXT | Mutual fund company name |
| scheme_name | TEXT | Name of mutual fund scheme |
| category | TEXT | Fund category |
| sub_category | TEXT | Fund sub-category |
| plan | TEXT | Direct or Regular plan |
| launch_date | TEXT | Scheme launch date |
| benchmark | TEXT | Benchmark index |
| expense_ratio_pct | REAL | Expense ratio percentage |
| exit_load_pct | REAL | Exit load percentage |
| min_sip_amount | REAL | Minimum SIP amount |
| min_lumpsum_amount | REAL | Minimum lump sum amount |
| fund_manager | TEXT | Fund manager name |
| risk_category | TEXT | Risk classification |
| sebi_category_code | TEXT | SEBI category code |

## 2. dim_date
| Column | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Date key in YYYYMMDD format |
| full_date | DATE | Complete calendar date |
| year | INTEGER | Calendar year |
| month | INTEGER | Month number |
| month_name | TEXT | Month name |
| quarter | INTEGER | Calendar quarter |

## 3. fact_nav
| Column | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique NAV record ID |
| amfi_code | INTEGER | Reference to mutual fund |
| date_id | INTEGER | Reference to date |
| nav | REAL | Net Asset Value |

## 4. fact_transactions
| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction ID |
| investor_id | TEXT | Investor identifier |
| amfi_code | INTEGER | Mutual fund scheme code |
| date_id | INTEGER | Transaction date key |
| transaction_type | TEXT | SIP, Lumpsum or Redemption |
| amount_inr | REAL | Transaction amount in INR |
| state | TEXT | Investor state |
| city | TEXT | Investor city |
| kyc_status | TEXT | KYC verification status |

## 5. fact_performance
| Column | Data Type | Description |
|---|---|---|
| performance_id | INTEGER | Unique performance record ID |
| amfi_code | INTEGER | Mutual fund scheme code |
| return_1yr_pct | REAL | One-year return percentage |
| return_3yr_pct | REAL | Three-year return percentage |
| return_5yr_pct | REAL | Five-year return percentage |
| expense_ratio_pct | REAL | Expense ratio percentage |
| sharpe_ratio | REAL | Risk-adjusted return measure |

## 6. fact_aum
| Column | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Unique AUM record ID |
| fund_house | TEXT | Mutual fund company |
| date_id | INTEGER | Reference to date |
| aum_crore | REAL | Assets under management in crore INR |
| num_schemes | INTEGER | Number of schemes |

## Data Sources
- Provided mutual fund CSV datasets.
- AMFI (Association of Mutual Funds in India).
- Project-provided investor transaction and fund performance datasets.

## Database
- Database: SQLite
- File: bluestock_mf.db
- Schema: Star Schema
- Tables: 2 Dimension Tables and 4 Fact Tables
