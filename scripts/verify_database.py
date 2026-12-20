
import sqlite3

conn = sqlite3.connect("bluestock_mf.db")

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

print("DATABASE SCHEMA VERIFICATION")

for table in tables:

    print(f"\nTable: {table}")

    cursor = conn.execute(
        f"PRAGMA table_info({table})"
    )

    for column in cursor.fetchall():
        print(column)

    print("Foreign Keys:")

    foreign_keys = conn.execute(
        f"PRAGMA foreign_key_list({table})"
    )

    print(foreign_keys.fetchall())

conn.close()
