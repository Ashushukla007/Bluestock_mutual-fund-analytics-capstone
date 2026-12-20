
-- ==========================================
-- MUTUAL FUND ANALYTICS CAPSTONE
-- 10 BUSINESS ANALYTICAL QUERIES
-- ==========================================

-- 1. Top 5 funds by AUM
SELECT
    f.fund_name,
    f.fund_house,
    a.aum_crore
FROM fact_aum AS a
JOIN dim_fund AS f
    ON a.fund_id = f.fund_id
ORDER BY a.aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month for each fund
SELECT
    f.fund_name,
    d.year,
    d.month,
    ROUND(AVG(n.nav), 2) AS avg_nav
FROM fact_nav AS n
JOIN dim_fund AS f
    ON n.fund_id = f.fund_id
JOIN dim_date AS d
    ON n.date_id = d.date_id
GROUP BY f.fund_name, d.year, d.month
ORDER BY d.year, d.month;


-- 3. SIP investment year-over-year growth
SELECT
    d.year,
    SUM(t.amount_inr) AS total_sip_amount
FROM fact_transactions AS t
JOIN dim_date AS d
    ON t.date_id = d.date_id
WHERE UPPER(t.transaction_type) = 'SIP'
GROUP BY d.year
ORDER BY d.year;


-- 4. Total transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- 5. Funds with expense ratio below 1%
SELECT
    f.fund_name,
    f.fund_house,
    p.expense_ratio_pct
FROM fact_performance AS p
JOIN dim_fund AS f
    ON p.fund_id = f.fund_id
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct ASC;


-- 6. Top 10 funds by 3-year returns
SELECT
    f.fund_name,
    p.return_3yr_pct
FROM fact_performance AS p
JOIN dim_fund AS f
    ON p.fund_id = f.fund_id
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 7. Transaction distribution by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount,
    ROUND(AVG(amount_inr), 2) AS average_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 8. Top 10 funds by number of investors
SELECT
    f.fund_name,
    COUNT(DISTINCT t.investor_id) AS unique_investors
FROM fact_transactions AS t
JOIN dim_fund AS f
    ON t.fund_id = f.fund_id
GROUP BY f.fund_name
ORDER BY unique_investors DESC
LIMIT 10;


-- 9. Monthly transaction amount trend
SELECT
    d.year,
    d.month,
    ROUND(SUM(t.amount_inr), 2) AS monthly_amount,
    COUNT(*) AS transaction_count
FROM fact_transactions AS t
JOIN dim_date AS d
    ON t.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


-- 10. Compare fund returns with benchmark
SELECT
    f.fund_name,
    p.return_3yr_pct,
    p.benchmark_3yr_pct,
    ROUND(
        p.return_3yr_pct - p.benchmark_3yr_pct,
        2
    ) AS excess_return
FROM fact_performance AS p
JOIN dim_fund AS f
    ON p.fund_id = f.fund_id
ORDER BY excess_return DESC;
