
import sqlite3
import pandas as pd

conn = sqlite3.connect("bluestock_mf.db")

with open("sql/queries.sql", "r") as file:
    sql_content = file.read()

sql_content = "\n".join(
    line for line in sql_content.splitlines()
    if not line.strip().startswith("--")
)

queries = [q.strip() for q in sql_content.split(";") if q.strip()]

print("Total Queries Found:", len(queries))

for i, query in enumerate(queries, 1):
    print(f"\nQUERY {i} RESULT")
    print("-" * 40)

    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()

print("\nAll Queries Executed Successfully!")
