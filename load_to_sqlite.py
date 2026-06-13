import os
import pandas as pd
from sqlalchemy import create_engine, text

DB_FILE = 'bluestock_mf.db'
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)

engine = create_engine(f'sqlite:///{DB_FILE}')

with engine.connect() as conn:
    with open('schema.sql', 'r') as f:
        schema_sql = f.read()
    for stmt in schema_sql.split(';'):
        if stmt.strip():
            conn.execute(text(stmt))

print("Schema created.")

tables = {
    '01_fund_master.csv': 'dim_fund',
    '02_nav_history.csv': 'fact_nav',
    '03_aum_by_fund_house.csv': 'fact_aum_fund_house',
    '04_monthly_sip_inflows.csv': 'fact_monthly_sip_inflows',
    '05_category_inflows.csv': 'fact_category_inflows',
    '06_industry_folio_count.csv': 'fact_industry_folio_count',
    '07_scheme_performance.csv': 'fact_performance',
    '08_investor_transactions.csv': 'fact_transactions',
    '09_portfolio_holdings.csv': 'fact_portfolio_holdings',
    '10_benchmark_indices.csv': 'dim_benchmark_indices',
    'dim_date.csv': 'dim_date'
}

for csv_file, table_name in tables.items():
    file_path = f'data/processed/{csv_file}'
    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df.to_sql(table_name, con=engine, if_exists='append', index=False)
        print(f"Loaded {len(df)} rows into {table_name}.")
    else:
        print(f"File {file_path} not found. Skipping...")

print("Data loading completed successfully!")
