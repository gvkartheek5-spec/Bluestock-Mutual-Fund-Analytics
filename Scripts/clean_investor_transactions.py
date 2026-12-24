import pandas as pd
import glob
import os

# 1. Locate raw dataset
files = glob.glob("Data/raw/*investor_transactions.csv")

if not files:
    raise FileNotFoundError("Investor transactions CSV not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Convert transaction date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# 4. Remove exact duplicate rows
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates()

# 5. Validate transaction amounts
invalid_amounts = (df["amount_inr"] <= 0).sum()
df = df[df["amount_inr"] > 0]

# 6. Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 7. Save cleaned dataset
os.makedirs("Data/Processed", exist_ok=True)

output_path = "Data/Processed/clean_investor_transactions.csv"
df.to_csv(output_path, index=False)

# 8. Final report
print("\nINVESTOR TRANSACTION CLEANING REPORT")
print("Final Shape:", df.shape)
print("Duplicates Removed:", duplicate_count)
print("Invalid Amounts Removed:", invalid_amounts)
print("Saved File:", output_path)

print("\nCLEANING COMPLETED SUCCESSFULLY!")