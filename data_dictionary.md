# BlueStocks Mutual Fund Data Dictionary

This document details the schema of the `bluestock_mf.db` SQLite database containing real-world mutual fund datasets.

## 1. dim_fund
Details of mutual fund schemes.
- `amfi_code` (INTEGER, PK): Unique AMFI identifier for the scheme.
- `fund_house` (TEXT): Name of the AMC (e.g., ICICI Prudential).
- `scheme_name` (TEXT): Name of the scheme.
- `category` (TEXT): Broad category (Equity, Debt, Hybrid).
- `sub_category` (TEXT): Specific sub-category (Large Cap, Mid Cap, etc.).
- `plan` (TEXT): Direct or Regular plan.
- `launch_date` (DATE): Launch date of the fund.
- `benchmark` (TEXT): Benchmark index against which performance is tracked.
- `expense_ratio_pct` (REAL): Total expense ratio in percentage.
- `exit_load_pct` (REAL): Exit load applicable in percentage.
- `min_sip_amount` (REAL): Minimum SIP investment amount in INR.
- `min_lumpsum_amount` (REAL): Minimum lumpsum investment amount in INR.
- `fund_manager` (TEXT): Name(s) of the fund manager(s).
- `risk_category` (TEXT): Risk level (e.g., Very High, High, Moderate).
- `sebi_category_code` (TEXT): SEBI categorisation code.

## 2. fact_nav
Daily Net Asset Value (NAV) history.
- `id` (INTEGER, PK): Auto-increment primary key.
- `amfi_code` (INTEGER): Foreign key linking to `dim_fund`.
- `date` (DATE): Date of the NAV.
- `nav` (REAL): Net Asset Value in INR.

## 3. fact_aum_fund_house
Monthly Assets Under Management by AMC.
- `id` (INTEGER, PK): Auto-increment primary key.
- `date` (DATE): Month reference.
- `fund_house` (TEXT): Name of the AMC.
- `aum_lakh_crore` (REAL): AUM in Lakh Crores.
- `aum_crore` (REAL): AUM in Crores.
- `num_schemes` (INTEGER): Total active schemes managed.

## 4. fact_monthly_sip_inflows
Industry-wide SIP inflows and metrics on a monthly basis.
- `id` (INTEGER, PK): Auto-increment primary key.
- `month` (TEXT): Month string (e.g., "2024-04").
- `sip_inflow_crore` (REAL): Total SIP inflows in Crores.
- `active_sip_accounts_crore` (REAL): Number of active SIP accounts in Crores.
- `new_sip_accounts_lakh` (REAL): New SIP accounts registered in Lakhs.
- `sip_aum_lakh_crore` (REAL): Total SIP AUM in Lakh Crores.
- `yoy_growth_pct` (REAL): Year-on-Year growth in percentage.

## 5. fact_category_inflows
Net inflows by fund category (e.g., Large Cap, Mid Cap).
- `id` (INTEGER, PK): Auto-increment primary key.
- `month` (TEXT): Month reference.
- `category` (TEXT): Scheme sub-category.
- `net_inflow_crore` (REAL): Net inflows for the category in Crores.

## 6. fact_industry_folio_count
Total folios (investor accounts) tracking over time.
- `id` (INTEGER, PK): Auto-increment primary key.
- `month` (TEXT): Month reference.
- `total_folios_crore` (REAL): Total folios across the industry in Crores.
- `equity_folios_crore` (REAL): Total equity folios.
- `debt_folios_crore` (REAL): Total debt folios.
- `hybrid_folios_crore` (REAL): Total hybrid folios.
- `others_folios_crore` (REAL): Total other folios.

## 7. fact_performance
Scheme performance metrics (returns, risk ratios).
- `amfi_code` (INTEGER, PK): Foreign key to `dim_fund`.
- `scheme_name` (TEXT): Fund Name.
- `fund_house` (TEXT): AMC Name.
- `category` (TEXT): Broad Category.
- `plan` (TEXT): Direct / Regular.
- `return_1yr_pct` (REAL): 1 Year trailing return.
- `return_3yr_pct` (REAL): 3 Year trailing return.
- `return_5yr_pct` (REAL): 5 Year trailing return.
- `benchmark_3yr_pct` (REAL): 3 Year return of the benchmark.
- `alpha` (REAL): Alpha ratio (excess return vs benchmark).
- `beta` (REAL): Beta ratio (volatility vs market).
- `sharpe_ratio` (REAL): Sharpe ratio (risk-adjusted return).
- `sortino_ratio` (REAL): Sortino ratio (downside risk-adjusted return).
- `std_dev_ann_pct` (REAL): Annualised standard deviation (volatility).
- `max_drawdown_pct` (REAL): Maximum drawdown observed.
- `aum_crore` (REAL): Current AUM in Crores.
- `expense_ratio_pct` (REAL): Expense ratio in percentage.
- `morningstar_rating` (INTEGER): Rating out of 5.
- `risk_grade` (TEXT): Risk assessment grade.
- `anomaly_flag` (BOOLEAN): True if returns are suspiciously high or missing.

## 8. fact_transactions
Detailed investor transaction logs.
- `id` (INTEGER, PK): Auto-increment primary key.
- `investor_id` (TEXT): Unique ID of the investor.
- `transaction_date` (DATE): Date of the transaction.
- `amfi_code` (INTEGER): Scheme AMFI code.
- `transaction_type` (TEXT): SIP, LUMPSUM, or REDEMPTION.
- `amount_inr` (REAL): Transaction amount in INR.
- `state` (TEXT): State of residence of the investor.
- `city` (TEXT): City of residence.
- `city_tier` (TEXT): Tier classification of the city (Tier 1/2/3).
- `age_group` (TEXT): Age bracket.
- `gender` (TEXT): Investor gender.
- `annual_income_lakh` (REAL): Self-declared annual income in Lakhs.
- `payment_mode` (TEXT): Mode of payment (UPI, Netbanking, etc.).
- `kyc_status` (TEXT): VERIFIED, PENDING, REJECTED.

## 9. fact_portfolio_holdings
Underlying stock holdings for the mutual funds.
- `id` (INTEGER, PK): Auto-increment primary key.
- `amfi_code` (INTEGER): Scheme AMFI code.
- `stock_symbol` (TEXT): NSE/BSE ticker symbol.
- `stock_name` (TEXT): Name of the company.
- `sector` (TEXT): GICS sector classification.
- `weight_pct` (REAL): Weightage in the scheme's portfolio.
- `market_value_cr` (REAL): Market value of holding in Crores.
- `current_price_inr` (REAL): Current stock price.
- `portfolio_date` (DATE): Date of the portfolio snapshot.

## 10. dim_benchmark_indices
Historical closing values of key indices (NIFTY50, etc.).
- `id` (INTEGER, PK): Auto-increment primary key.
- `date` (DATE): Date of the market close.
- `index_name` (TEXT): Name of the index.
- `close_value` (REAL): Closing value of the index.
