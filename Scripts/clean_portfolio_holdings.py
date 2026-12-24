import pandas as pd
import os
import glob

# 1. Load portfolio holdings dataset
files = glob.glob("Data/raw/*portfolio_holdings.csv")

if not files:
    raise FileNotFoundError("Portfolio holdings dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 3. Remove exact duplicate rows
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates()

# 4. Convert date columns automatically
for col in df.columns:
    if "date" in col.lower():
        df[col] = pd.to_datetime(df[col], errors="coerce")

# 5. Handle missing values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(0)
    elif pd.api.types.is_datetime64_any_dtype(df[col]):
        continue
    else:
        df[col] = df[col].fillna("Unknown")

# 6. Save cleaned dataset
os.makedirs("Data/Processed", exist_ok=True)

output_path = "Data/Processed/clean_portfolio_holdings.csv"
df.to_csv(output_path, index=False)

# 7. Final report
print("\nPORTFOLIO HOLDINGS CLEANING REPORT")
print("Final Shape:", df.shape)
print("Duplicates Removed:", duplicate_count)
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nData Types:")
print(df.dtypes)
print("\nSaved File:", output_path)

print("\nPORTFOLIO CLEANING COMPLETED!")