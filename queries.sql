-- 1. Top 5 funds by AUM
SELECT scheme_name, fund_house, category, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Monthly average NAV for a specific fund (e.g. 119551 - ICICI Pru)
SELECT strftime('%Y-%m', date) AS month, AVG(nav) AS avg_nav
FROM fact_nav
WHERE amfi_code = 119551
GROUP BY month
ORDER BY month;

-- 3. SIP YoY Growth over time
SELECT month, sip_inflow_crore, yoy_growth_pct
FROM fact_monthly_sip_inflows
WHERE yoy_growth_pct IS NOT NULL
ORDER BY month;

-- 4. Total transaction amount by state
SELECT state, SUM(amount_inr) AS total_investment, COUNT(*) AS num_transactions
FROM fact_transactions
WHERE transaction_type IN ('SIP', 'LUMPSUM')
GROUP BY state
ORDER BY total_investment DESC;

-- 5. Funds with expense ratio < 1.0%
SELECT amfi_code, scheme_name, expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

-- 6. Top 5 sectors across all portfolios by market value
SELECT sector, SUM(market_value_cr) AS total_market_value
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC
LIMIT 5;

-- 7. Monthly trend of active SIP accounts
SELECT month, active_sip_accounts_crore
FROM fact_monthly_sip_inflows
ORDER BY month;

-- 8. Compare Large Cap vs Mid Cap category inflows
SELECT month, category, net_inflow_crore
FROM fact_category_inflows
WHERE category IN ('Large Cap', 'Mid Cap')
ORDER BY month, category;

-- 9. Top 5 holdings for a specific fund (e.g. 119551)
SELECT stock_symbol, stock_name, weight_pct
FROM fact_portfolio_holdings
WHERE amfi_code = 119551
ORDER BY weight_pct DESC
LIMIT 5;

-- 10. Average 3-year return by fund category
SELECT category, AVG(return_3yr_pct) AS avg_3yr_return
FROM fact_performance
WHERE return_3yr_pct IS NOT NULL
GROUP BY category
ORDER BY avg_3yr_return DESC;
