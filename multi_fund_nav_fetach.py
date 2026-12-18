
import requests
import pandas as pd
import time

funds = {
    125497: "SBI Small Cap",
    120586: "ICICI Prudential Large Cap",
    119018: "HDFC Large Cap",
    118632: "Nippon India Large Cap",
    120465: "Axis Large Cap",
    120152: "Kotak Large Cap"
}

all_data = []

for code, fund_name in funds.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["data"])
    df["nav"] = pd.to_numeric(df["nav"])
    df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y")

    df["scheme_code"] = code
    df["fund_name"] = fund_name

    all_data.append(df)

    print(fund_name, "| Latest NAV:", df.iloc[0]["nav"])

    time.sleep(1)

final_df = pd.concat(all_data, ignore_index=True)

final_df.to_csv(
    "data/raw/all_funds_nav.csv",
    index=False
)

print("\nTotal NAV Records:", len(final_df))
print("All fund NAV data saved successfully!")
