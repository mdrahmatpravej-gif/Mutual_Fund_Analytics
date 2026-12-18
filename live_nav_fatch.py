
import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

nav_data = pd.DataFrame(data["data"])

nav_data["nav"] = pd.to_numeric(nav_data["nav"])
nav_data["date"] = pd.to_datetime(
    nav_data["date"], format="%d-%m-%Y"
)

nav_data.to_csv(
    "data/raw/live_nav_sbi_small_cap.csv",
    index=False
)

print("Fund:", data["meta"]["scheme_name"])
print("Latest NAV:", nav_data.iloc[0]["nav"])
print("NAV Date:", nav_data.iloc[0]["date"])
print("Total Records:", len(nav_data))
print("Live NAV data saved successfully!")
