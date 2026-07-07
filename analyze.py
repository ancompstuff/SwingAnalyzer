"""
analyze.py

Entry point for the Swing Analyzer project.

"""

from loader import load_data

FILE_NAME = "data/WINFUT_F_0_5min.csv"

print("Loading data...")

try:
    df = load_data(FILE_NAME)

    print("Success!\n")

    print(f"Rows loaded : {len(df)}")
    print(f"Columns     : {list(df.columns)}")

    print("\nFirst five rows:")
    print(df.head())

except Exception as e:
    print("\nERROR")
    print(e)