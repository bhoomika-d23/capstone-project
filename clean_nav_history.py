import pandas as pd
import os
import glob

files = glob.glob("NAV_Data/*.csv")

nav_data = []

scheme_codes = {
    "Axis_Bluechip.csv": 119092,
    "ICICI_Bluechip.csv": 120503,
    "Kotak_Bluechip.csv": 120841,
    "Nippon_Large_Cap.csv": 118632,
    "SBI_Bluechip.csv": 119551
}

for file in files:

    data = pd.read_csv(file)
    file_name = os.path.basename(file)
    data["amfi_code"] = scheme_codes[file_name]

    nav_data.append(data)

    print("Loaded:", file_name)

    df = pd.concat(nav_data, ignore_index=True)

    print("\nTotal Record:", len(df))

df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
df = df.dropna(subset=["date"])
df = df.sort_values(["amfi_code","date"])
df["nav"] = df.groupby("amfi_code")["nav"].ffill()
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)
df = df[df["nav"] > 0]
df = df.reset_index(drop=True)

os.makedirs("Data/processed", exist_ok=True)
df.to_csv("Data/processed/clean_nav.csv", index=False)

print("\nNAV DATA CLEANING COMPLETED")

print("Total records:", len(df))
print("Unique schemes:", df["amfi_code"].nunique())
print("Missing NAV:", df["nav"].isna().sum())
print("Duplicate records:", df.duplicated(
    subset=["amfi_code", "date"]
).sum())

print("\nFirst five records:")
print(df.head())

print("\nCleaned file saved successfully!")
