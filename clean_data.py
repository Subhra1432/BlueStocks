import os
import pandas as pd
import numpy as np

os.makedirs('data/processed', exist_ok=True)
print("Starting actual data cleaning...")

# 02_nav_history.csv
try:
    df_nav = pd.read_csv('data/raw/02_nav_history.csv')
    df_nav['date'] = pd.to_datetime(df_nav['date'], format='mixed', dayfirst=False)
    df_nav.drop_duplicates(inplace=True)
    df_nav = df_nav[df_nav['nav'] > 0]
    df_nav.sort_values(by=['amfi_code', 'date'], inplace=True)
    
    # Forward-fill missing dates
    all_dates = pd.date_range(start=df_nav['date'].min(), end=df_nav['date'].max(), freq='D')
    filled_navs = []
    for code, group in df_nav.groupby('amfi_code'):
        group = group.set_index('date').reindex(all_dates)
        group['amfi_code'] = code
        group['nav'] = group['nav'].ffill()
        group.index.name = 'date'
        filled_navs.append(group.reset_index())
        
    df_nav_clean = pd.concat(filled_navs, ignore_index=True)
    df_nav_clean.dropna(subset=['nav'], inplace=True)
    df_nav_clean.to_csv('data/processed/02_nav_history.csv', index=False)
    print("02_nav_history.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning 02_nav_history.csv: {e}")

# 08_investor_transactions.csv
try:
    df_tx = pd.read_csv('data/raw/08_investor_transactions.csv')
    df_tx['transaction_date'] = pd.to_datetime(df_tx['transaction_date'], format='mixed')
    
    # Standardise transaction_type
    df_tx['transaction_type'] = df_tx['transaction_type'].str.strip().str.upper()
    df_tx['transaction_type'] = df_tx['transaction_type'].replace({'LUMP': 'LUMPSUM', 'REDEEM': 'REDEMPTION'})
    valid_tx_types = ['SIP', 'LUMPSUM', 'REDEMPTION']
    df_tx = df_tx[df_tx['transaction_type'].isin(valid_tx_types)]
    
    # Validate amount_inr > 0
    df_tx = df_tx[df_tx['amount_inr'] > 0]
    
    # Check KYC status
    df_tx['kyc_status'] = df_tx['kyc_status'].str.upper()
    valid_kyc = ['VERIFIED', 'PENDING', 'REJECTED']
    df_tx = df_tx[df_tx['kyc_status'].isin(valid_kyc)]
    
    df_tx.to_csv('data/processed/08_investor_transactions.csv', index=False)
    print("08_investor_transactions.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning 08_investor_transactions.csv: {e}")

# 07_scheme_performance.csv
try:
    df_perf = pd.read_csv('data/raw/07_scheme_performance.csv')
    cols_to_check = ['return_1yr_pct', 'return_3yr_pct', 'return_5yr_pct']
    for col in cols_to_check:
        df_perf[col] = pd.to_numeric(df_perf[col], errors='coerce')
        
    df_perf['anomaly_flag'] = False
    for col in cols_to_check:
        df_perf.loc[df_perf[col] > 100, 'anomaly_flag'] = True
        df_perf.loc[df_perf[col].isna(), 'anomaly_flag'] = True
        
    df_perf = df_perf[(df_perf['expense_ratio_pct'] >= 0.1) & (df_perf['expense_ratio_pct'] <= 2.5)]
    df_perf.to_csv('data/processed/07_scheme_performance.csv', index=False)
    print("07_scheme_performance.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning 07_scheme_performance.csv: {e}")

# Other files
other_files = [
    '01_fund_master.csv', '03_aum_by_fund_house.csv', '04_monthly_sip_inflows.csv',
    '05_category_inflows.csv', '06_industry_folio_count.csv', '09_portfolio_holdings.csv',
    '10_benchmark_indices.csv'
]
for file in other_files:
    try:
        if os.path.exists(f'data/raw/{file}'):
            df = pd.read_csv(f'data/raw/{file}')
            df.dropna(how='all', inplace=True)
            df.drop_duplicates(inplace=True)
            df.to_csv(f'data/processed/{file}', index=False)
            print(f"{file} cleaned and saved.")
    except Exception as e:
        print(f"Error processing {file}: {e}")

print("Data cleaning completed.")
