-- queries.sql
-- 10 Analytical SQL Queries for BlueStocks Mutual Fund Data

-- 1. Top 5 funds by AUM (Latest available date)
SELECT f.fund_name, a.report_date, a.aum_cr 
FROM fact_aum a
JOIN dim_fund f ON a.amfi_code = f.amfi_code
WHERE a.report_date = (SELECT MAX(report_date) FROM fact_aum)
ORDER BY a.aum_cr DESC
LIMIT 5;

-- 2. Average NAV per month
SELECT d.year, d.month, f.fund_name, AVG(n.nav) as avg_nav
FROM fact_nav n
JOIN dim_date d ON n.date = d.date
JOIN dim_fund f ON n.amfi_code = f.amfi_code
GROUP BY d.year, d.month, f.fund_name
ORDER BY d.year, d.month, f.fund_name;

-- 3. SIP YoY growth (Total SIP amount per year)
SELECT d.year, SUM(t.amount) as total_sip_amount
FROM fact_transactions t
JOIN dim_date d ON t.transaction_date = d.date
WHERE t.transaction_type = 'SIP'
GROUP BY d.year
ORDER BY d.year;

-- 4. Transactions by state
SELECT i.state, COUNT(t.transaction_id) as num_transactions, SUM(t.amount) as total_volume
FROM fact_transactions t
JOIN dim_investor i ON t.investor_id = i.investor_id
GROUP BY i.state
ORDER BY total_volume DESC;

-- 5. Funds with expense_ratio < 1%
SELECT f.fund_name, p.expense_ratio
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio < 1.0
ORDER BY p.expense_ratio ASC;

-- 6. Total Redemption vs Lumpsum per month
SELECT d.year, d.month, t.transaction_type, SUM(t.amount) as total_amount
FROM fact_transactions t
JOIN dim_date d ON t.transaction_date = d.date
WHERE t.transaction_type IN ('REDEMPTION', 'LUMPSUM')
GROUP BY d.year, d.month, t.transaction_type
ORDER BY d.year, d.month, t.transaction_type;

-- 7. Best performing fund based on 3-year return
SELECT f.fund_name, p."3yr_return"
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p."3yr_return" DESC
LIMIT 1;

-- 8. Number of unique investors per fund
SELECT f.fund_name, COUNT(DISTINCT t.investor_id) as unique_investors
FROM fact_transactions t
JOIN dim_fund f ON t.amfi_code = f.amfi_code
GROUP BY f.fund_name
ORDER BY unique_investors DESC;

-- 9. AMC wise total AUM (Latest available date)
SELECT amc.amc_name, SUM(a.aum_cr) as total_aum_cr
FROM fact_aum a
JOIN dim_fund f ON a.amfi_code = f.amfi_code
JOIN dim_amc amc ON f.amc_id = amc.amc_id
WHERE a.report_date = (SELECT MAX(report_date) FROM fact_aum)
GROUP BY amc.amc_name
ORDER BY total_aum_cr DESC;

-- 10. Daily Average NAV vs Sensex
SELECT d.date, AVG(n.nav) as avg_daily_nav, m.sensex
FROM fact_nav n
JOIN dim_date d ON n.date = d.date
JOIN fact_market m ON d.date = m.date
GROUP BY d.date, m.sensex
ORDER BY d.date;
