import pandas as pd
import sqlite3
from pathlib import Path

DB_NAME = "bluestock_mf.db"
PROCESSED = Path("data/processed")

conn = sqlite3.connect(DB_NAME)

files = [
    "02_nav_history_clean.csv",
    "07_scheme_performance_clean.csv",
    "08_investor_transactions_clean.csv"
]

for file in files:
    path = PROCESSED / file

    if path.exists():
        table_name = file.replace(".csv", "").replace("_clean", "")
        df = pd.read_csv(path)

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"Loaded {table_name} -> {len(df)} rows")

conn.close()

print("Database Created Successfully")