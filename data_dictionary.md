# BlueStocks Mutual Fund Data Dictionary

This document describes the schema, tables, and columns in the `bluestock_mf.db` SQLite database.

## Dimension Tables

### `dim_amc`
Contains details about Asset Management Companies.
- **amc_id** (TEXT): Primary Key. Unique identifier for the AMC.
- **amc_name** (TEXT): Name of the Asset Management Company.
- **incorporation_date** (DATE): The date the AMC was incorporated.

### `dim_fund`
Contains details about specific mutual funds / schemes.
- **amfi_code** (TEXT): Primary Key. Unique identifier for the fund provided by AMFI.
- **fund_name** (TEXT): The name of the mutual fund scheme.
- **category** (TEXT): Fund category (e.g., Equity, Debt, Hybrid).
- **amc_id** (TEXT): Foreign Key referencing `dim_amc.amc_id`.

### `dim_investor`
Contains details about investors.
- **investor_id** (TEXT): Primary Key. Unique identifier for the investor.
- **name** (TEXT): Full name of the investor.
- **state** (TEXT): The state where the investor resides.

### `dim_distributor`
Contains details about mutual fund distributors.
- **arn_code** (TEXT): Primary Key. AMFI Registration Number of the distributor.
- **distributor_name** (TEXT): Name of the distributor entity or individual.
- **city** (TEXT): City where the distributor operates.

### `dim_date`
Date dimension table to support time-series analysis.
- **date** (TEXT): Primary Key. Date in `YYYY-MM-DD` format.
- **year** (INTEGER): Year extracted from date.
- **month** (INTEGER): Month extracted from date.
- **day** (INTEGER): Day of the month.
- **day_of_week** (TEXT): Name of the day (e.g., Monday).
- **is_weekend** (BOOLEAN): True if Saturday or Sunday, False otherwise.

---

## Fact Tables

### `fact_nav`
Daily Net Asset Value (NAV) history for funds.
- **id** (INTEGER): Primary Key. Auto-incremented ID.
- **amfi_code** (TEXT): Foreign Key referencing `dim_fund.amfi_code`.
- **date** (TEXT): Foreign Key referencing `dim_date.date`.
- **nav** (REAL): Net Asset Value for the fund on the given date.

### `fact_transactions`
Records of investor transactions (SIP, Lumpsum, Redemption).
- **transaction_id** (TEXT): Primary Key. Unique identifier for the transaction.
- **investor_id** (TEXT): Foreign Key referencing `dim_investor.investor_id`.
- **amfi_code** (TEXT): Foreign Key referencing `dim_fund.amfi_code`.
- **transaction_date** (TEXT): Foreign Key referencing `dim_date.date`.
- **transaction_type** (TEXT): Type of transaction (`SIP`, `LUMPSUM`, `REDEMPTION`).
- **amount** (REAL): Transaction amount in INR.
- **kyc_status** (TEXT): KYC status of the transaction (`VERIFIED`, `PENDING`, `REJECTED`).

### `fact_performance`
Historical performance metrics of the funds.
- **amfi_code** (TEXT): Primary Key, Foreign Key referencing `dim_fund.amfi_code`.
- **1yr_return** (REAL): 1-year annualized return percentage.
- **3yr_return** (REAL): 3-year annualized return percentage.
- **5yr_return** (REAL): 5-year annualized return percentage.
- **expense_ratio** (REAL): Annual expense ratio of the fund (range 0.1 to 2.5).
- **anomaly_flag** (BOOLEAN): True if performance data contains anomalies or outliers.

### `fact_aum`
Historical Assets Under Management (AUM) for funds.
- **id** (INTEGER): Primary Key. Auto-incremented ID.
- **amfi_code** (TEXT): Foreign Key referencing `dim_fund.amfi_code`.
- **report_date** (TEXT): Foreign Key referencing `dim_date.date`.
- **aum_cr** (REAL): Assets Under Management in Crores.

### `fact_portfolio`
Portfolio holdings of the mutual funds.
- **id** (INTEGER): Primary Key. Auto-incremented ID.
- **amfi_code** (TEXT): Foreign Key referencing `dim_fund.amfi_code`.
- **holding_name** (TEXT): Name of the underlying stock, bond, or asset held by the fund.
- **weightage_percent** (REAL): Percentage of the fund's total assets allocated to this holding.

### `fact_market`
Daily market indices for benchmarking.
- **date** (TEXT): Primary Key, Foreign Key referencing `dim_date.date`.
- **nifty_50** (REAL): Closing value of the Nifty 50 index.
- **sensex** (REAL): Closing value of the BSE Sensex index.
