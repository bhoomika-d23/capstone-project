import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///database/bluestock_mf.db")
funds = pd.read_csv("Data/processed/fund_master.csv",
dtype={"scheme_code":str}
)

nav = pd.read_csv("Data/processed/clean_nav.csv",
 dtype={"amfi_code": str}
 )

transactions = pd.read_csv("Data/processed/clean_transaction.csv",
 dtype={"amfi_code": str}
 )

performance = pd.read_csv("Data/processed/clean_scheme_performance.csv",
 dtype={"amfi_code": str}
 )
print("All CSV files loaded successfully")

funds = funds.rename(columns={
    "scheme_code": "amfi_code",
    "scheme_category": "category"
})

funds["amfi_code"] = funds["amfi_code"].str.strip()
funds["plan"] = None

funds = funds[
    ["amfi_code", "fund_house", "scheme_name",
     "scheme_type", "category", "plan",
     "isin_growth", "isin_div_reinvestment"]
]
performance = performance.rename(columns={
    "std_dev_ann_pct": "std_dev_pct"
})
performance = performance[
   ["amfi_code", "return_1yr_pct", "return_3yr_pct",
     "return_5yr_pct", "benchmark_3yr_pct", "alpha",
     "beta", "sharpe_ratio", "sortino_ratio",
     "std_dev_pct", "max_drawdown_pct", "aum_crore",
     "expense_ratio_pct", "morningstar_rating", "risk_grade"]
]
existing_funds = pd.read_sql(
    "SELECT amfi_code FROM dim_fund",
    engine
)
missing_codes = performance[
    ~performance["amfi_code"].isin(existing_funds["amfi_code"])
]  

new_funds = performance[
    performance["amfi_code"].isin(missing_codes["amfi_code"])
][["amfi_code"]].drop_duplicates()

new_funds = new_funds.merge(
    pd.read_csv(
        "Data/processed/clean_scheme_performance.csv",
        dtype={"amfi_code": str}
    )[["amfi_code", "fund_house", "scheme_name",
       "category", "plan"]].drop_duplicates("amfi_code"),
    on="amfi_code",
    how="left"
)

new_funds["scheme_type"] = None
new_funds["isin_growth"] = None
new_funds["isin_div_reinvestment"] = None

new_funds = new_funds[
    ["amfi_code", "fund_house", "scheme_name",
     "scheme_type", "category", "plan",
     "isin_growth", "isin_div_reinvestment"]
]

# Add missing funds
if not new_funds.empty:
    new_funds.to_sql(
        "dim_fund",
        engine,
        if_exists="append",
        index=False
    )

print("New fund records added:", len(new_funds))
nav["amfi_code"] = nav["amfi_code"].str.strip()

nav["nav_was_filled"] = 0

nav = nav[
    ["amfi_code", "date", "nav", "nav_was_filled"]
]

transactions["amfi_code"] = transactions["amfi_code"].str.strip()

existing_nav = pd.read_sql(
    "SELECT amfi_code, date FROM fact_nav",
    engine
)

nav = nav.merge(
    existing_nav,
    on=["amfi_code", "date"],
    how="left",
    indicator=True
)

nav = nav[nav["_merge"] == "left_only"].drop(
    columns=["_merge"]
)
existing_transactions = pd.read_sql(
    "SELECT investor_id, transaction_date, amfi_code, "
    "transaction_type, amount_inr FROM fact_transactions",
    engine
)
transactions = transactions.merge(
    existing_transactions,
    on=["investor_id", "transaction_date", "amfi_code",
        "transaction_type", "amount_inr"],
    how="left",
    indicator=True
)
transactions = transactions[
    transactions["_merge"] == "left_only"
].drop(columns=["_merge"])

if not nav.empty:
    nav.to_sql(
        "fact_nav",
        engine,
        if_exists="append",
        index=False
    )

if not transactions.empty:
    transactions.to_sql(
        "fact_transactions",
        engine,
        if_exists="append",
        index=False
    )

existing_performance = pd.read_sql(
    "SELECT amfi_code FROM fact_performance",
    engine
)

performance = performance[
    ~performance["amfi_code"].isin(
        existing_performance["amfi_code"]
    )
]
if not performance.empty:
    performance.to_sql(
        "fact_performance",
        engine,
        if_exists="append",
        index=False
    )
tables = [
    "dim_fund",
    "fact_nav",
    "fact_transactions",
    "fact_performance"
]

print("\nDATABASE RECORD COUNTS")
for table in tables:
    result = pd.read_sql(
        f"SELECT COUNT(*) AS total FROM {table}",
        engine
    )
    print(table, ":", result.iloc[0]["total"])
print("\nData loading completed!")

