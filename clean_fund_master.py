import pandas as pd
from pathlib import Path

fund_master = pd.read_csv("Data/raw/fund_master.csv")

print("Original shape:", fund_master.shape)

fund_master.columns = fund_master.columns.str.strip()

for col in fund_master.select_dtypes(include="object").columns:
    fund_master[col] = fund_master[col].str.strip()

fund_master = fund_master.drop_duplicates()


fund_master = fund_master.dropna(subset=["scheme_code"])

output_path = Path("Data/processed/clean_fund_master.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

fund_master.to_csv(output_path, index=False)

# Check final data
print("Cleaned shape:", fund_master.shape)
print("Missing values:\n", fund_master.isnull().sum())
print("Duplicate rows:", fund_master.duplicated().sum())
print("Cleaned Fund Master saved successfully!")