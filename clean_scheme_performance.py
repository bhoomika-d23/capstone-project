import pandas as pd
import os
df = pd.read_csv("Data/raw/scheme_performance.csv")

print("Scheme PerformanceData loaded")
print("Total Records:", len(df))

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
print("\nAvailable Columns:")
print(df.columns.tolist())

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

for column in df.columns:
    if any(word in column for word in ["return", "cagr", "sharpe"]):
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )
print("\nReturn and Sharpe columns converted to numeric.") 

sharpe_columns = [
    column for column in df.columns
    if "sharpe" in column
]
if sharpe_columns:
    for column in sharpe_columns:
        df[column + "_flag"] = df[column] < 0
        print("\nNegative Sharpe ratios in", column)
        print((df[column] < 0).sum())
else:
    print("\nNo Sharpe ratio column found.")

if "expense_ratio" in df.columns:

    df["expense_ratio"] = pd.to_numeric(
        df["expense_ratio"],
       errors="coerce" 
    )   
    if df["expense_ratio"].max() <= 0.025:
        df["expense_ratio"] = df["expense_ratio"] * 100

    df["expense_ratio_flag"] = (
        (df["expense_ratio"] < 0.1) |
        (df["expense_ratio"] > 2.5)
    )
    print("\nExpense Ratio Check")
    print("Invalid Expense Ratios:",
          df["expense_ratio_flag"].sum())

else:
    print("\nExpense Ratio column not found.")
before = len(df)
df = df.drop_duplicates()
print("\nDuplicate Records Removed:", before - len(df))

print("\nFinal Dataset")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("\nMissing Values:")
print(df.isnull().sum())

os.makedirs("Data/processed", exist_ok=True)
df.to_csv("Data/processed/clean_scheme_performance.csv",index=False)
print("\nCleaned scheme performance file saved successfully!")
