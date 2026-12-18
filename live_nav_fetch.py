import requests
import pandas as pd
import os

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url, timeout=30)

print("Status Code:", response.status_code)

response.raise_for_status()

data = response.json()

fund_name = data["meta"]["scheme_name"]
fund_house = data["meta"]["fund_house"]

print("\nFund Name:", fund_name)
print("Fund House:", fund_house)

nav_df = pd.DataFrame(data["data"])

print("\nNAV History:")
print(nav_df.head())

print("\nTotal NAV Records:", len(nav_df))

os.makedirs("data/raw", exist_ok=True)

output_file = "data/raw/hdfc_top100_nav.csv"

nav_df.to_csv(output_file, index=False)

print("\nNAV data saved successfully!")
print("File Location:", output_file)