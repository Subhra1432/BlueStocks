import os
import pandas as pd
import numpy as np

# Ensure target directory exists
os.makedirs('data/processed', exist_ok=True)

print("Starting data cleaning...")

# 1. nav_history.csv
try:
    df_nav = pd.read_csv('data/raw/nav_history.csv')
    
    # Parse dates to datetime (handling mixed formats using dayfirst=False as fallback or pd.to_datetime with infer_datetime_format if available)
    df_nav['date'] = pd.to_datetime(df_nav['date'], format='mixed', dayfirst=False)
    
    # Remove duplicates
    df_nav.drop_duplicates(inplace=True)
    
    # Validate NAV > 0
    df_nav = df_nav[df_nav['nav'] > 0]
    
    # Sort by amfi_code + date
    df_nav.sort_values(by=['amfi_code', 'date'], inplace=True)
    
    # Create complete date range per amfi_code to forward-fill missing NAV
    all_dates = pd.date_range(start=df_nav['date'].min(), end=df_nav['date'].max(), freq='D')
    
    filled_navs = []
    for code, group in df_nav.groupby('amfi_code'):
        group = group.set_index('date').reindex(all_dates)
        group['amfi_code'] = code
        group['nav'] = group['nav'].ffill() # Forward fill
        group.index.name = 'date'
        filled_navs.append(group.reset_index())
        
    df_nav_clean = pd.concat(filled_navs, ignore_index=True)
    # Drop any remaining NaNs at the beginning
    df_nav_clean.dropna(subset=['nav'], inplace=True)
    
    df_nav_clean.to_csv('data/processed/nav_history.csv', index=False)
    print("nav_history.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning nav_history.csv: {e}")

# 2. investor_transactions.csv
try:
    df_tx = pd.read_csv('data/raw/investor_transactions.csv')
    
    # Fix date formats
    df_tx['transaction_date'] = pd.to_datetime(df_tx['transaction_date'], format='mixed')
    
    # Standardise transaction_type
    df_tx['transaction_type'] = df_tx['transaction_type'].str.strip().str.upper()
    df_tx['transaction_type'] = df_tx['transaction_type'].replace({
        'LUMP': 'LUMPSUM',
        'REDEEM': 'REDEMPTION'
    })
    # Filter to only expected values
    valid_tx_types = ['SIP', 'LUMPSUM', 'REDEMPTION']
    df_tx = df_tx[df_tx['transaction_type'].isin(valid_tx_types)]
    
    # Validate amount > 0
    # For redemptions, maybe amount is sometimes negative? The prompt says "validate amount > 0"
    df_tx = df_tx[df_tx['amount'] > 0]
    
    # Check KYC status enum
    valid_kyc = ['VERIFIED', 'PENDING', 'REJECTED']
    df_tx = df_tx[df_tx['kyc_status'].isin(valid_kyc)]
    
    df_tx.to_csv('data/processed/investor_transactions.csv', index=False)
    print("investor_transactions.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning investor_transactions.csv: {e}")

# 3. scheme_performance.csv
try:
    df_perf = pd.read_csv('data/raw/scheme_performance.csv')
    
    # Validate returns are numeric
    cols_to_check = ['1yr_return', '3yr_return', '5yr_return']
    for col in cols_to_check:
        df_perf[col] = pd.to_numeric(df_perf[col], errors='coerce')
        
    # Flag anomalies (e.g. returns > 100%)
    df_perf['anomaly_flag'] = False
    for col in cols_to_check:
        df_perf.loc[df_perf[col] > 100, 'anomaly_flag'] = True
        df_perf.loc[df_perf[col].isna(), 'anomaly_flag'] = True
        
    # Check expense_ratio range (0.1% - 2.5%)
    # Let's filter out or just flag. We'll filter out the invalid ones to "clean" it.
    df_perf = df_perf[(df_perf['expense_ratio'] >= 0.1) & (df_perf['expense_ratio'] <= 2.5)]
    
    df_perf.to_csv('data/processed/scheme_performance.csv', index=False)
    print("scheme_performance.csv cleaned and saved.")
except Exception as e:
    print(f"Error cleaning scheme_performance.csv: {e}")

# Process remaining 7 CSVs simply by copying or basic cleaning
other_files = [
    'fund_details.csv', 'amc_details.csv', 'investor_details.csv',
    'distributor_details.csv', 'aum_history.csv', 'scheme_portfolio.csv',
    'market_indices.csv'
]

for file in other_files:
    try:
        df = pd.read_csv(f'data/raw/{file}')
        df.dropna(how='all', inplace=True)
        df.drop_duplicates(inplace=True)
        df.to_csv(f'data/processed/{file}', index=False)
        print(f"{file} cleaned and saved.")
    except Exception as e:
        print(f"Error processing {file}: {e}")

print("Data cleaning completed.")
