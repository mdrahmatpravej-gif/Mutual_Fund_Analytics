
import requests
import time

found = []

for offset in range(0, 10000, 1000):

    url = "https://api.mfapi.in/mf"
    params = {"limit": 1000, "offset": offset}

    try:
        response = requests.get(url, params=params, timeout=30)

        if response.status_code == 429:
            print("API rate limit reached. Stopping.")
            break

        response.raise_for_status()

        for scheme in response.json():
            name = scheme.get("schemeName", "").upper()

            if "TOP 100" in name:
                found.append(scheme)

        print("Checked:", offset)

        time.sleep(3)

    except requests.RequestException as error:
        print("Error:", error)
        break

print("Matching schemes:", found)
