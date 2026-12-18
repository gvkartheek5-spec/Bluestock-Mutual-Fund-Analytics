import requests
import pandas as pd
import os
import time

# Five mutual fund schemes
schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

# Create output folder
os.makedirs("data/raw", exist_ok=True)

# Fetch NAV data
for fund, code in schemes.items():

    print("\nFetching:", fund)

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        # Extract NAV records
        nav_df = pd.DataFrame(data["data"])

        # Save CSV
        filename = f"data/raw/{fund}_NAV.csv"
        nav_df.to_csv(filename, index=False)

        print("Scheme Code:", code)
        print("Records:", len(nav_df))
        print("Saved:", filename)

    except Exception as e:
        print("Error:", e)

    time.sleep(1)

print("\nFive scheme NAV fetching completed!")