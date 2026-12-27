CREATE TABLE IF NOT EXISTS dim_fund(
    amfi_code TEXT PRIMARY KEY,
    fund_house TEXT,
    scheme_name TEXT,
    scheme_type TEXT,
    category TEXT,
    plan TEXT,
    isin_growth TEXT,
    isin_div_reinvestment TEXT
);

CREATE TABLE IF NOT EXISTS fact_nav(
    amfi_code TEXT,
    date DATE,
    nav REAL,
    nav_was_filled INTEGER,

    PRIMARY KEY(amfi_code,date),
    FOREIGN KEY(amfi_code)
    REFERENCES dim_fund (amfi_code)
);

CREATE TABLE IF NOT EXISTS fact_transactions (

    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,

    investor_id TEXT,
    transaction_date DATE,
    amfi_code TEXT,
    transaction_type TEXT,
    amount_inr REAL,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh REAL,
    payment_mode TEXT,
    kyc_status TEXT,

    FOREIGN KEY (amfi_code)
    REFERENCES dim_fund(amfi_code)

);

CREATE TABLE IF NOT EXISTS fact_performance (

    amfi_code TEXT PRIMARY KEY,

    return_1yr_pct REAL,
    return_3yr_pct REAL,
    return_5yr_pct REAL,
    benchmark_3yr_pct REAL,
    alpha REAL,
    beta REAL,
    sharpe_ratio REAL,
    sortino_ratio REAL,
    std_dev_pct REAL,
    max_drawdown_pct REAL,
    aum_crore REAL,
    expense_ratio_pct REAL,
    morningstar_rating INTEGER,
    risk_grade TEXT,

    FOREIGN KEY (amfi_code)
    REFERENCES dim_fund(amfi_code)

);

