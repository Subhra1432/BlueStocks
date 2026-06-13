-- schema.sql
-- Star schema design for BlueStocks Mutual Fund Data

-- =======================
-- DIMENSION TABLES
-- =======================

CREATE TABLE dim_amc (
    amc_id TEXT PRIMARY KEY,
    amc_name TEXT,
    incorporation_date DATE
);

CREATE TABLE dim_fund (
    amfi_code TEXT PRIMARY KEY,
    fund_name TEXT,
    category TEXT,
    amc_id TEXT,
    FOREIGN KEY (amc_id) REFERENCES dim_amc(amc_id)
);

CREATE TABLE dim_investor (
    investor_id TEXT PRIMARY KEY,
    name TEXT,
    state TEXT
);

CREATE TABLE dim_distributor (
    arn_code TEXT PRIMARY KEY,
    distributor_name TEXT,
    city TEXT
);

CREATE TABLE dim_date (
    date TEXT PRIMARY KEY,
    year INTEGER,
    month INTEGER,
    day INTEGER,
    day_of_week TEXT,
    is_weekend BOOLEAN
);

-- =======================
-- FACT TABLES
-- =======================

CREATE TABLE fact_nav (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code TEXT,
    date TEXT,
    nav REAL,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code),
    FOREIGN KEY (date) REFERENCES dim_date(date)
);

CREATE TABLE fact_transactions (
    transaction_id TEXT PRIMARY KEY,
    investor_id TEXT,
    amfi_code TEXT,
    transaction_date TEXT,
    transaction_type TEXT,
    amount REAL,
    kyc_status TEXT,
    FOREIGN KEY (investor_id) REFERENCES dim_investor(investor_id),
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code),
    FOREIGN KEY (transaction_date) REFERENCES dim_date(date)
);

CREATE TABLE fact_performance (
    amfi_code TEXT PRIMARY KEY,
    "1yr_return" REAL,
    "3yr_return" REAL,
    "5yr_return" REAL,
    expense_ratio REAL,
    anomaly_flag BOOLEAN,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_aum (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code TEXT,
    report_date TEXT,
    aum_cr REAL,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code),
    FOREIGN KEY (report_date) REFERENCES dim_date(date)
);

CREATE TABLE fact_portfolio (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code TEXT,
    holding_name TEXT,
    weightage_percent REAL,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_market (
    date TEXT PRIMARY KEY,
    nifty_50 REAL,
    sensex REAL,
    FOREIGN KEY (date) REFERENCES dim_date(date)
);
