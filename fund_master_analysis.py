import pandas as pd
import glob

# Find the actual Fund Master filename
files = glob.glob("data/raw/*fund_master.csv")

if not files:
    print("Fund Master file not found!")
else:
    file_path = files[0]

    print("Loading file:", file_path)

    # Load dataset
    df = pd.read_csv(file_path)

    print("\nDataset Shape:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nUnique Values in Each Column:")

    for column in df.columns:
        print("\n", column)
        print("Unique Count:", df[column].nunique())
        print(df[column].dropna().unique()[:20])