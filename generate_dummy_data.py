import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

os.makedirs('data/raw', exist_ok=True)

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# 1. nav_history.csv
# Needs: date parsing issues, unsorted, missing NAV (weekends), duplicates, NAV <= 0
dates = [datetime(2023, 1, 1) + timedelta(days=i) for i in range(30)]
amfi_codes = ['100001', '100002', '100003']
nav_data = []
for code in amfi_codes:
    nav = 100.0
    for date in dates:
        # Add some weekend gaps
        if date.weekday() >= 5 and random.random() < 0.8:
            continue
        
        # Add random noise to nav
        nav = nav + random.uniform(-1, 1.5)
        
        # Mess up date format sometimes
        date_str = date.strftime('%Y-%m-%d')
        if random.random() < 0.2:
            date_str = date.strftime('%d/%m/%Y')
        elif random.random() < 0.1:
            date_str = date.strftime('%Y/%m/%d')
            
        nav_data.append({'amfi_code': code, 'date': date_str, 'nav': nav})

# Add duplicates and negative NAVs
nav_data.append(nav_data[0])
nav_data.append(nav_data[5])
nav_data.append({'amfi_code': '100001', 'date': '2023-01-15', 'nav': -5.0})
nav_data.append({'amfi_code': '100002', 'date': '2023-01-20', 'nav': 0.0})

# Shuffle
random.shuffle(nav_data)
pd.DataFrame(nav_data).to_csv('data/raw/nav_history.csv', index=False)

# 2. investor_transactions.csv
# Needs: standardise transaction_type, validate amount > 0, fix date formats, check KYC status
tx_types = ['SIP', ' Lumpsum ', 'redemption', 'sip', 'LUMP', 'Redeem']
kyc_statuses = ['VERIFIED', 'PENDING', 'REJECTED', 'UNKNOWN', 'INVALID_STATUS']
tx_data = []
for i in range(100):
    date = datetime(2023, random.randint(1, 12), random.randint(1, 28))
    date_str = date.strftime('%Y-%m-%d') if random.random() > 0.3 else date.strftime('%d-%m-%Y')
    
    amount = round(random.uniform(500, 50000), 2)
    # Add negative amounts
    if random.random() < 0.1:
        amount = -amount
        
    tx_data.append({
        'transaction_id': f'TXN{i:04d}',
        'investor_id': f'INV{random.randint(1, 20):03d}',
        'amfi_code': random.choice(amfi_codes),
        'transaction_date': date_str,
        'transaction_type': random.choice(tx_types),
        'amount': amount,
        'kyc_status': random.choice(kyc_statuses)
    })
pd.DataFrame(tx_data).to_csv('data/raw/investor_transactions.csv', index=False)

# 3. scheme_performance.csv
# Needs: numeric returns, flag anomalies, expense_ratio range (0.1 - 2.5)
perf_data = []
for code in amfi_codes:
    perf_data.append({
        'amfi_code': code,
        '1yr_return': round(random.uniform(5, 20), 2),
        '3yr_return': round(random.uniform(20, 50), 2),
        '5yr_return': str(round(random.uniform(40, 100), 2)), # string type
        'expense_ratio': round(random.uniform(0.5, 2.0), 2)
    })
# Anomalies
perf_data.append({
    'amfi_code': '100004',
    '1yr_return': 'N/A',
    '3yr_return': 300.0, # anomaly
    '5yr_return': 500.0,
    'expense_ratio': 3.5 # Out of bounds
})
perf_data.append({
    'amfi_code': '100005',
    '1yr_return': 10.0,
    '3yr_return': 20.0,
    '5yr_return': 30.0,
    'expense_ratio': 0.05 # Out of bounds
})
pd.DataFrame(perf_data).to_csv('data/raw/scheme_performance.csv', index=False)

# 4. fund_details.csv
fund_data = [
    {'amfi_code': '100001', 'fund_name': 'Blue Chip Equity Fund', 'category': 'Equity', 'amc_id': 'AMC01'},
    {'amfi_code': '100002', 'fund_name': 'Mid Cap Growth Fund', 'category': 'Equity', 'amc_id': 'AMC01'},
    {'amfi_code': '100003', 'fund_name': 'Liquid Debt Fund', 'category': 'Debt', 'amc_id': 'AMC02'},
    {'amfi_code': '100004', 'fund_name': 'Flexi Cap Fund', 'category': 'Equity', 'amc_id': 'AMC03'},
    {'amfi_code': '100005', 'fund_name': 'Gilt Fund', 'category': 'Debt', 'amc_id': 'AMC02'},
]
pd.DataFrame(fund_data).to_csv('data/raw/fund_details.csv', index=False)

# 5. amc_details.csv
amc_data = [
    {'amc_id': 'AMC01', 'amc_name': 'Alpha AMC', 'incorporation_date': '2000-01-01'},
    {'amc_id': 'AMC02', 'amc_name': 'Beta AMC', 'incorporation_date': '2005-05-15'},
    {'amc_id': 'AMC03', 'amc_name': 'Gamma AMC', 'incorporation_date': '2010-10-10'}
]
pd.DataFrame(amc_data).to_csv('data/raw/amc_details.csv', index=False)

# 6. investor_details.csv
investor_data = [{'investor_id': f'INV{i:03d}', 'name': f'Investor {i}', 'state': random.choice(['MH', 'KA', 'DL', 'TN', 'WB'])} for i in range(1, 21)]
pd.DataFrame(investor_data).to_csv('data/raw/investor_details.csv', index=False)

# 7. distributor_details.csv
dist_data = [{'arn_code': f'ARN{i:04d}', 'distributor_name': f'Distributor {i}', 'city': random.choice(['Mumbai', 'Bangalore', 'Delhi'])} for i in range(1, 6)]
pd.DataFrame(dist_data).to_csv('data/raw/distributor_details.csv', index=False)

# 8. aum_history.csv
aum_data = []
for code in amfi_codes + ['100004', '100005']:
    for month in range(1, 13):
        aum_data.append({
            'amfi_code': code,
            'report_date': f'2023-{month:02d}-28',
            'aum_cr': round(random.uniform(100, 5000), 2)
        })
pd.DataFrame(aum_data).to_csv('data/raw/aum_history.csv', index=False)

# 9. scheme_portfolio.csv
port_data = []
for code in ['100001', '100002']:
    for i in range(5):
        port_data.append({
            'amfi_code': code,
            'holding_name': f'Stock {chr(65+i)}',
            'weightage_percent': round(random.uniform(2, 10), 2)
        })
pd.DataFrame(port_data).to_csv('data/raw/scheme_portfolio.csv', index=False)

# 10. market_indices.csv
idx_data = []
for month in range(1, 13):
    idx_data.append({
        'date': f'2023-{month:02d}-28',
        'nifty_50': round(random.uniform(17000, 20000), 2),
        'sensex': round(random.uniform(58000, 65000), 2)
    })
pd.DataFrame(idx_data).to_csv('data/raw/market_indices.csv', index=False)

print("Generated 10 mock CSVs in data/raw/")
