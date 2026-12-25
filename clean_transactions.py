import pandas as pd
import os

df = pd.read_csv("Data/raw/investor_transactions.csv")
print("Original Data Loaded")
print("Total Records:", len(df))

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

    df["transaction_type"] = df["transaction_type"].replace({
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "lump sum": "Lumpsum",
        "redemption": "Redemption",
    })

    print("\nTransaction Types:")
    print(df["transaction_type"].value_counts(dropna=False))

    df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

before = len(df)
df = df[df["amount_inr"] > 0].copy()
print("\nInvalid Amount Records Removed:", before - len(df))

df["kyc_status"] = df["kyc_status"].str.strip().str.lower()
    
df["kyc_status"] = df["kyc_status"].replace({
    "verfied": "Verified",
    "pending": "Pending",
    "rejected": "Rejected"
})
print("\nKYC Status:")
print(df["kyc_status"].value_counts(dropna=False))

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

before = len(df)
df = df.drop_duplicates()
print("\nDuplicate Record Removed:", before - len(df))


print("\nFinal Dataset")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("\nMissing Values:")
print(df.isnull().sum())

os.makedirs("Data/processed", exist_ok=True)
df.to_csv(
    "Data/processed/clean_transaction.csv",
    index=False
)

print("\nCleaned transaction file saved successfully")
    

