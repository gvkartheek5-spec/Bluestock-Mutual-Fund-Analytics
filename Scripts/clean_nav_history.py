import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "Data" / "raw"
PROCESSED_DIR = BASE_DIR / "Data" / "Processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 50)
print("BLUESTOCK - NAV HISTORY DATA CLEANING")
print("=" * 50)

# 1. Locate and load CSV
files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not files:
    raise FileNotFoundError("NAV History CSV not found!")

df = pd.read_csv(files[0])

print("\nOriginal dataset shape:", df.shape)

# 2. Standardize column names
df.columns = df.columns.str.strip().str.lower()

# 3. Validate required columns
required = ["amfi_code", "date", "nav"]

if not all(col in df.columns for col in required):
    raise ValueError("Required columns are missing!")

df = df[required].copy()

# 4. Convert data types
df["amfi_code"] = pd.to_numeric(
    df["amfi_code"], errors="coerce"
)

df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

df["nav"] = pd.to_numeric(
    df["nav"], errors="coerce"
)

# 5. Remove invalid fund codes and dates
df = df.dropna(subset=["amfi_code", "date"])

df["amfi_code"] = df["amfi_code"].astype("int64")

# 6. Sort by fund code and date
df = df.sort_values(
    ["amfi_code", "date"]
).reset_index(drop=True)

# 7. Remove duplicate fund-date records
duplicate_count = df.duplicated(
    subset=["amfi_code", "date"]
).sum()

df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
).copy()

# 8. Replace zero and negative NAV with missing values
df.loc[df["nav"] <= 0, "nav"] = float("nan")

missing_before_fill = df["nav"].isna().sum()

# 9. Forward-fill missing NAV within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# 10. Remove remaining missing NAV values
df = df.dropna(subset=["nav"])

# 11. Final validation
assert (df["nav"] > 0).all()
assert not df.duplicated(
    subset=["amfi_code", "date"]
).any()

# 12. Save cleaned dataset
output_file = PROCESSED_DIR / "nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

# 13. Display cleaning report
print("\n========== CLEANING REPORT ==========")
print("Final dataset shape:", df.shape)
print("Duplicates removed:", duplicate_count)
print("Missing NAV before filling:", missing_before_fill)
print("Missing values after cleaning:")
print(df.isnull().sum())
print("\nData types:")
print(df.dtypes)
print("\nInvalid NAV values:", (df["nav"] <= 0).sum())
print("\nSaved file:", output_file)

print("\nNAV HISTORY CLEANING COMPLETED!")