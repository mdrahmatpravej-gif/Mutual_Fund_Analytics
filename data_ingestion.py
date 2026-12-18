
import pandas as pd
from pathlib import Path

data_folder = Path("data/raw")

csv_files = list(data_folder.glob("*.csv"))

print("Total CSV Files:", len(csv_files))

for file in csv_files:
    print("\n------------------------------")
    print("Dataset:", file.name)

    df = pd.read_csv(file)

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
