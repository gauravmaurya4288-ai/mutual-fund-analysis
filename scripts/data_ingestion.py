import pandas as pd
import os

DATA_FOLDER = "data/raw"

csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print(f"\nFound {len(csv_files)} CSV files")

for file in csv_files:

    print("\n" + "="*70)
    print(f"Dataset: {file}")

    filepath = os.path.join(DATA_FOLDER, file)

    df = pd.read_csv(filepath)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())