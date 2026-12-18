
import sqlite3

db_path = "data/processed/mutual_fund.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

queries = {
    "Total Funds": "SELECT COUNT(*) FROM fund_master",

    "Total NAV Records": "SELECT COUNT(*) FROM nav_history",

    "Live NAV Records": "SELECT COUNT(*) FROM live_nav_history",

    "Latest 10 NAV Records": """
        SELECT amfi_code, date, nav
        FROM nav_history
        ORDER BY date DESC
        LIMIT 10
    """,

    "Latest NAV of All 6 Funds": """
        SELECT fund_name, scheme_code, date, nav
        FROM live_nav_history
        WHERE date = (
            SELECT MAX(date)
            FROM live_nav_history AS latest
            WHERE latest.scheme_code = live_nav_history.scheme_code
        )
        ORDER BY fund_name
    """,

    "Fund House Count": """
        SELECT fund_house, COUNT(*)
        FROM fund_master
        GROUP BY fund_house
        ORDER BY COUNT(*) DESC
    """
}

for title, query in queries.items():
    print("\n", title)
    print("-" * 40)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

conn.close()
