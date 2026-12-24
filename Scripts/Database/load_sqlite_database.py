import pandas as pd
import re
from pathlib import Path
from sqlalchemy import create_engine

# Project directories
ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "Data" / "Processed"
DB_DIR = ROOT / "Database"

# Create database directory
DB_DIR.mkdir(parents=True, exist_ok=True)

# SQLite database connection
DB_PATH = DB_DIR / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

print("Starting SQLite database loading...")

# Find cleaned CSV files
csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    print("ERROR: No CSV files found in Data/Processed")
else:
    for file in csv_files:
        df = pd.read_csv(file)

        # Convert filename into SQL table name
        table_name = re.sub(r"[^a-zA-Z0-9_]", "_", file.stem).lower()

        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print(f"Loaded: {file.name}")
        print(f"Table: {table_name}")
        print(f"Rows: {len(df)}")

    print("\nDATABASE LOADING COMPLETED!")

engine.dispose()
print(f"Database location: {DB_PATH}")