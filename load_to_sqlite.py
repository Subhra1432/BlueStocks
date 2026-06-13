import sqlite3
import pandas as pd
from sqlalchemy import create_engine
import os

db_path = 'bluestock_mf.db'

# Connect to SQLite using sqlite3 to execute schema
conn = sqlite3.connect(db_path)
with open('schema.sql', 'r') as f:
    schema_sql = f.read()

# Enable foreign keys
conn.execute("PRAGMA foreign_keys = ON;")
# Execute schema script
conn.executescript(schema_sql)
conn.commit()
conn.close()

# Now use sqlalchemy to load data
engine = create_engine(f'sqlite:///{db_path}')

def load_table(csv_name, table_name, if_exists='append'):
    file_path = f'data/processed/{csv_name}'
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df.to_sql(table_name, con=engine, if_exists=if_exists, index=False)
        print(f"Loaded {len(df)} rows into {table_name}")
        return df
    else:
        print(f"File not found: {file_path}")
        return pd.DataFrame()

print("Starting data load...")

# 1. Load Dimension Tables
df_amc = load_table('amc_details.csv', 'dim_amc')
df_fund = load_table('fund_details.csv', 'dim_fund')
df_investor = load_table('investor_details.csv', 'dim_investor')
df_distributor = load_table('distributor_details.csv', 'dim_distributor')

# Generate and load dim_date
# Get unique dates from all fact tables
all_dates = set()
for file in ['nav_history.csv', 'investor_transactions.csv', 'aum_history.csv', 'market_indices.csv']:
    if os.path.exists(f'data/processed/{file}'):
        df = pd.read_csv(f'data/processed/{file}')
        date_col = 'transaction_date' if 'transaction' in file else ('report_date' if 'aum' in file else 'date')
        all_dates.update(df[date_col].dropna().unique())

if all_dates:
    df_date = pd.DataFrame({'date': list(all_dates)})
    df_date['date'] = pd.to_datetime(df_date['date'])
    df_date['year'] = df_date['date'].dt.year
    df_date['month'] = df_date['date'].dt.month
    df_date['day'] = df_date['date'].dt.day
    df_date['day_of_week'] = df_date['date'].dt.day_name()
    df_date['is_weekend'] = df_date['date'].dt.dayofweek >= 5
    df_date['date'] = df_date['date'].dt.strftime('%Y-%m-%d')
    df_date.to_sql('dim_date', con=engine, if_exists='append', index=False)
    print(f"Loaded {len(df_date)} rows into dim_date")

# 2. Load Fact Tables
# Ensure dates are strings in YYYY-MM-DD format if needed, but sqlite handles it fine usually if they match dim_date
load_table('nav_history.csv', 'fact_nav')
load_table('investor_transactions.csv', 'fact_transactions')
load_table('scheme_performance.csv', 'fact_performance')
load_table('aum_history.csv', 'fact_aum')
load_table('scheme_portfolio.csv', 'fact_portfolio')
load_table('market_indices.csv', 'fact_market')

print("Data load complete.")
