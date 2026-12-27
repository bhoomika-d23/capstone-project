1.**Project Overview**
This document describes raw datasets, cleaned datasets and database tables used in Mutual Funds Analytics project. It includes column names, data types and data srouces.

2.**Raw Data files**
Raw Data files contain original information collected before data cleaning.
## Raw data
|File Name| Description | Data Source |
|---|---|---|
|fund_master.csv | Contains mutual fund scheme details | Original dataset|
|investor_transactions.csv| Contains investor transaction details| Original dataset|
|raw_NAV_data.csv | Contains historical NAV records |Original dataset|
|scheme_performance.csv | Contains mutual fund returns and performance metrics | original dataset|


3.**Processed Data files:**
Processed files conatin cleaned data used for further analysis

## Processed Files
|File Name | Description |
|---|---|
|fund_master.csv |Cleaned mutual fund scheme information.|
|clean_transaction.csv|Cleaned historical NAV records|
|clean_nav.csv| Cleaned historical NAV records.|
|clean_scheme_performance.csv |Cleaned mutual fund performance data.|

4.**Database Tables**
The cleaned datasets are stored in an SQLite database named bluestock_mf.db. The database contains four tables that organises mutual fund information, NAV history, investor transactions, and fund performance.
## 4.1 dim_fund
|Column Name |Data Type |Description |
|---|---|---|
|amfi_code|TEXT|Unique identifier for each mutual fund scheme|
|fund_house|TEXT|Name of the mutual fund company|
|scheme_name|TEXT|Name of the mutual fund scheme|
|scheme_type|TEXT|Type of mutual fund scheme|
|category|TEXT|Category of the mutual fund|
|plan|TEXT|Mutual fund plan information|
|isin_growth|TEXT|ISIN code for the growth option|
|isin_div_reinvestment|TEXT|ISIN code for the dividend reinvestment option|

**Primary Key:** `amfi_code`

### 4.2 fact_nav
| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | TEXT | Identifies the mutual fund scheme |
| date | DATE | Date on which the NAV was recorded |
| nav | REAL | Net Asset Value of the mutual fund |
| nav_was_filled | INTEGER | Indicates whether a missing NAV value was filled during data cleaning |

**Primary Key:** `amfi_code`, `date`
**Foreign Key:** `amfi_code` references `dim_fund(amfi_code)`

### 4.3 fact_transactions
| Column Name | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique identifier for each transaction |
| investor_id | TEXT | Identifies the investor |
| transaction_date | DATE | Date of the transaction |
| amfi_code | TEXT | Identifies the mutual fund scheme |
| transaction_type | TEXT | Type of transaction, such as SIP, Lumpsum, or Redemption |
| amount_inr | REAL | Transaction amount in Indian Rupees |
| state | TEXT | Investor's state |
| city | TEXT | Investor's city |
| city_tier | TEXT | Classification of the city |
| age_group | TEXT | Age group of the investor |
| gender | TEXT | Gender information |
| annual_income_lakh | REAL | Investor's annual income in lakhs |
| payment_mode | TEXT | Mode of payment |
| kyc_status | TEXT | KYC verification status |

**Primary Key:** `transaction_id`
**Foreign Key:** `amfi_code` references `dim_fund(amfi_code)`


### 4.4 fact_performance

| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | TEXT | Identifies the mutual fund scheme |
| return_1yr_pct | REAL | One-year return percentage |
| return_3yr_pct | REAL | Three-year return percentage |
| return_5yr_pct | REAL | Five-year return percentage |
| benchmark_3yr_pct | REAL | Three-year benchmark return percentage |
| alpha | REAL | Measures returns relative to the benchmark |
| beta | REAL | Measures sensitivity to market movements |
| sharpe_ratio | REAL | Measures risk-adjusted returns |
| sortino_ratio | REAL | Measures returns relative to downside risk |
| std_dev_pct | REAL | Standard deviation of returns |
| max_drawdown_pct | REAL | Maximum observed decline in fund value |
| aum_crore | REAL | Assets Under Management in crores |
| expense_ratio_pct | REAL | Annual expense ratio percentage |
| morningstar_rating | INTEGER | Mutual fund rating |
| risk_grade | TEXT | Risk classification of the fund |

**Primary Key:** `amfi_code`
**Foreign Key:** `amfi_code` references `dim_fund(amfi_code)`

