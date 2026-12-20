
-- 1. Top 5 Mutual Funds by AUM
SELECT
    fund_house,
    SUM(aum_crore) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC
LIMIT 5;


-- 2. Average NAV Month-wise
SELECT
    d.year,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_id = d.date_id
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 3. SIP Transactions Year-wise
SELECT
    d.year,
    COUNT(*) AS total_sip_transactions,
    SUM(t.amount_inr) AS total_sip_amount
FROM fact_transactions t
JOIN dim_date d ON t.date_id = d.date_id
WHERE UPPER(t.transaction_type) = 'SIP'
GROUP BY d.year
ORDER BY d.year;


-- 4. Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Funds with Expense Ratio Below 1%
SELECT
    f.scheme_name,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct ASC;

-- 6. Top 10 Funds by 3-Year Returns
SELECT
    f.scheme_name,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 7. Transaction Summary by Type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 8. KYC Status Analysis
SELECT
    kyc_status,
    COUNT(*) AS total_investors
FROM fact_transactions
GROUP BY kyc_status
ORDER BY total_investors DESC;


-- 9. Year-wise AUM Growth
SELECT
    d.year,
    ROUND(SUM(a.aum_crore), 2) AS total_aum_crore
FROM fact_aum a
JOIN dim_date d ON a.date_id = d.date_id
GROUP BY d.year
ORDER BY d.year;


-- 10. Top 10 Funds by 5-Year Returns
SELECT
    f.scheme_name,
    p.return_5yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.return_5yr_pct IS NOT NULL
ORDER BY p.return_5yr_pct DESC
LIMIT 10;
