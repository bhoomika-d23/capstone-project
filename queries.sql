--query 1
SELECT
      d.scheme_name,
      d.fund_house,
      p.aum_crore
FROM dim_fund d
JOIN fact_performance p
    ON d.amfi_code = p.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;    

--query2
SELECT 
   strftime('%Y-%m', date) AS month,
   amfi_code
   ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY 
    strftime('%Y-%m', date),
    amfi_code
ORDER BY month, amfi_code;


--query3
WITH yearly_sip AS (
    SELECT
        strftime('%Y', transaction_date) AS year,
        SUM(amount_inr) AS total_sip_inflow
    FROM fact_transactions
    WHERE transaction_type LIKE '%SIP%'
    GROUP BY strftime('%Y', transaction_date)
),

sip_growth AS (
    SELECT
        year,
        total_sip_inflow,
        LAG(total_sip_inflow) OVER (
            ORDER BY year
        ) AS previous_year_inflow
    FROM yearly_sip
)

SELECT
    year,
    total_sip_inflow,
    previous_year_inflow,
    ROUND(
        (total_sip_inflow - previous_year_inflow)
        * 100.0 / previous_year_inflow,
        2
    ) AS yoy_growth_percentage
FROM sip_growth
ORDER BY year;


--query4
SELECT
    state,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

--query 5
SELECT
     amfi_code,
     expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;     

--query 6 (avg 3 year  returns by fund )
SELECT 
     d.category,
     ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return
FROM dim_fund d
JOIN fact_performance p
    ON d.amfi_code = p.amfi_code
GROUP BY d.category
ORDER BY average_3yr_return DESC;    

--query 7 (top 5 MF by sharpe ratio)
SELECT 
    d.scheme_name,
    p.amfi_code,
    p.sharpe_ratio,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund d
     ON p.amfi_code = d.amfi_code
WHERE p.sharpe_ratio IS NOT NULL
ORDER BY sharpe_ratio DESC
LIMIT 5;  

--query 8(txn by investor age group)
SELECT
     age_group,
COUNT(transaction_id)  AS total_transactions 
FROM fact_transactions
WHERE age_group IS NOT NULL
GROUP BY age_group
ORDER BY total_transactions DESC;

--query 9(total txn amt by payment mode)
SELECT
    payment_mode,
    ROUND(SUM(amount_inr), 2) as total_txn_amount
FROM fact_transactions
WHERE payment_mode IS NOT NULL
GROUP BY payment_mode
ORDER BY total_txn_amount DESC;

--query 10 (avg mutual fund returns by risk grade)
SELECT
    risk_grade,
    ROUND(AVG(return_1yr_pct), 2) AS average_1yr_return,
    ROUND(AVG(return_3yr_pct), 2) AS average_3yr_return,
    ROUND(AVG(return_5yr_pct), 2) AS average_5yr_return

FROM fact_performance
WHERE risk_grade IS NOT NULL
GROUP BY risk_grade
ORDER BY risk_grade;