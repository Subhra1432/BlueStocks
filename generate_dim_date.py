import pandas as pd
import os

# Generate date range from 2020 to 2030
dates = pd.date_range(start='2020-01-01', end='2030-12-31')
df_date = pd.DataFrame({
    'date': dates,
    'year': dates.year,
    'month': dates.month,
    'day': dates.day,
    'quarter': dates.quarter,
    'day_of_week': dates.day_name(),
    'is_weekend': dates.dayofweek >= 5
})

# Convert date back to string for SQLite consistency
df_date['date'] = df_date['date'].dt.strftime('%Y-%m-%d')
df_date.to_csv('data/processed/dim_date.csv', index=False)
print("Generated dim_date.csv in data/processed/")
