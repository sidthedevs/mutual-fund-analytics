import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

PROCESSED.mkdir(exist_ok=True)

files = [
    "02_nav_history.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv"
]

for file in files:

    print(f"\nProcessing {file}")

    df = pd.read_csv(RAW / file)

    df = df.drop_duplicates()

    for col in df.columns:

        if "date" in col.lower():
            try:
                df[col] = pd.to_datetime(df[col])
            except:
                pass

    output_name = file.replace(".csv", "_clean.csv")

    df.to_csv(
        PROCESSED / output_name,
        index=False
    )

    print("Rows:", len(df))

print("\nAll files cleaned successfully")