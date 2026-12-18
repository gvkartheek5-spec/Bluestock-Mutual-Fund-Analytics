import pandas as pd
import glob
import os

print("STARTING AMFI SCHEME CODE VALIDATION")

# Step 1: Locate datasets
fund_file = glob.glob("data/raw/*fund_master.csv")[0]
nav_file = glob.glob("data/raw/*nav_history.csv")[0]

# Step 2: Load datasets
fund_master = pd.read_csv(fund_file)
nav_history = pd.read_csv(nav_file)

# Step 3: Extract AMFI codes
fund_codes = set(
    fund_master["amfi_code"].dropna().astype(int).astype(str)
)

nav_codes = set(
    nav_history["amfi_code"].dropna().astype(int).astype(str)
)

# Step 4: Compare codes
matched_codes = fund_codes.intersection(nav_codes)
missing_codes = fund_codes.difference(nav_codes)

extra_nav_codes = nav_codes.difference(fund_codes)

# Step 5: Display results
print("\nVALIDATION RESULTS")
print("-------------------------")

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))
print("Matched Codes:", len(matched_codes))
print("Missing Codes:", len(missing_codes))
print("Extra NAV Codes:", len(extra_nav_codes))

print("\nMissing AMFI Codes:")
print(sorted(missing_codes))

# Step 6: Save validation results
os.makedirs("data/processed", exist_ok=True)

validation_df = pd.DataFrame({
    "amfi_code": sorted(fund_codes),
    "validation_status": [
        "Matched" if code in nav_codes else "Missing"
        for code in sorted(fund_codes)
    ]
})

validation_df.to_csv(
    "data/processed/amfi_validation.csv",
    index=False
)

# Step 7: Save missing codes
pd.DataFrame({
    "missing_amfi_code": sorted(missing_codes)
}).to_csv(
    "data/processed/missing_amfi_codes.csv",
    index=False
)

print("\nFiles saved successfully!")
print("1. data/processed/amfi_validation.csv")
print("2. data/processed/missing_amfi_codes.csv")

print("\nAMFI VALIDATION COMPLETED!")