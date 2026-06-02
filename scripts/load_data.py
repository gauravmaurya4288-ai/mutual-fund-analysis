import pandas as pd
import os

folder = "data/raw"

csv_files = [f for f in os.listdir(folder) if f.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files")

for file in csv_files:
    print("\n" + "="*60)
    print(f"Dataset: {file}")

    df = pd.read_csv(os.path.join(folder, file))

    print("\nShape:")
    print(df.shape)

    print("\nDtypes:")
    print(df.dtypes)

    print("\nHead:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())