import pandas as pd
import os
import glob

DATA_FOLDER = "data/raw"

csv_files = glob.glob(os.path.join(DATA_FOLDER, "*.csv"))

print("Total CSV files found:", len(csv_files))

datasets = {}

for file in csv_files:

    name = os.path.basename(file).replace(".csv", "")

    df = pd.read_csv(file)

    datasets[name] = df

    print("\n------------------------------")
    print("Dataset Name:", name)

    # Step 5: Dataset inspection
    print("Shape:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

print("\nData ingestion completed!")