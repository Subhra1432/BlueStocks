# 📊 BlueStocks — Mutual Fund Analytics Data Pipeline

> **Capstone Project | Bluestock Fintech Internship**  
> A production-grade data engineering pipeline for Indian Mutual Fund analytics using real AMFI/SEBI datasets.

---

## 🗂️ Project Overview

BlueStocks is an end-to-end data pipeline that ingests, cleans, and models 10 real-world mutual fund datasets into a **SQLite star-schema warehouse**, enabling 10+ analytical SQL queries on NAV trends, SIP growth, investor behaviour, and fund performance.

---

## 📁 Repository Structure

```
BlueStocks/
├── data/
│   ├── raw/                    # Original 10 source CSVs
│   └── processed/              # Cleaned & validated CSVs
├── clean_data.py               # Data cleaning pipeline
├── generate_dim_date.py        # Date dimension generator
├── load_to_sqlite.py           # SQLAlchemy DB loader
├── schema.sql                  # Star schema DDL
├── queries.sql                 # 10 analytical SQL queries
├── data_dictionary.md          # Full column documentation
└── bluestock_mf.db             # SQLite database (6 MB)
```

---

## 📦 Datasets (10 CSVs)

| # | File | Description | Rows |
|---|------|-------------|------|
| 01 | `01_fund_master.csv` | Fund metadata (AMC, category, expense ratio) | 40 |
| 02 | `02_nav_history.csv` | Daily NAV history per fund | 46,000+ |
| 03 | `03_aum_by_fund_house.csv` | Monthly AUM by AMC | 90 |
| 04 | `04_monthly_sip_inflows.csv` | Industry SIP inflows & YoY growth | 48 |
| 05 | `05_category_inflows.csv` | Net inflows by fund category | 144 |
| 06 | `06_industry_folio_count.csv` | Monthly total investor folio count | 21 |
| 07 | `07_scheme_performance.csv` | Returns, Sharpe ratio, Alpha, Beta | 40 |
| 08 | `08_investor_transactions.csv` | Simulated investor transactions | 32,778 |
| 09 | `09_portfolio_holdings.csv` | Fund portfolio holdings by stock | 322 |
| 10 | `10_benchmark_indices.csv` | Daily benchmark index values | 8,050 |

---

## 🏗️ Star Schema Design

```
                    ┌──────────────┐
                    │   dim_date   │
                    └──────┬───────┘
                           │
      ┌────────────────┬───┴────┬──────────────────┐
      │                │        │                  │
┌─────▼──────┐  ┌──────▼─────┐ │  ┌───────────────▼──┐
│  fact_nav  │  │fact_transac│ │  │ fact_performance  │
└─────┬──────┘  └──────┬─────┘ │  └───────────────────┘
      │                │       │
      └────────┬────────┘       │
               │                │
         ┌─────▼──────┐   ┌─────▼──────────────┐
         │  dim_fund  │   │fact_portfolio_hold. │
         └────────────┘   └────────────────────┘
```

**Tables:** `dim_fund`, `dim_date`, `fact_nav`, `fact_transactions`, `fact_performance`, `fact_aum_fund_house`, `fact_category_inflows`, `fact_monthly_sip_inflows`, `fact_industry_folio_count`, `fact_portfolio_holdings`, `dim_benchmark_indices`

---

## 🧹 Data Cleaning Rules

| Dataset | Cleaning Applied |
|---------|-----------------|
| `nav_history` | Parse dates, sort by fund+date, **forward-fill** missing NAVs (holidays/weekends), remove duplicates, validate NAV > 0 |
| `investor_transactions` | Standardise `transaction_type` → SIP/LUMPSUM/REDEMPTION, validate `amount_inr > 0`, enforce KYC enum (VERIFIED/PENDING/REJECTED) |
| `scheme_performance` | Coerce return columns to numeric, flag anomalies (return > 100%), validate `expense_ratio` between 0.1%–2.5% |
| All others | Drop fully-empty rows, remove duplicates |

---

## 🔍 Analytical SQL Queries

1. **Top 5 funds by AUM**
2. **Monthly average NAV** per fund
3. **SIP YoY Growth** trend
4. **Total investment by state** (geographic breakdown)
5. **Funds with expense ratio < 1%** (Direct plan filter)
6. **Top 5 sectors** by portfolio market value
7. **Active SIP accounts** monthly trend
8. **Large Cap vs Mid Cap** net inflow comparison
9. **Top 5 stock holdings** for a given fund
10. **Average 3-year return by category**

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy sqlalchemy
```

### Step 1 — Clean the Data
```bash
python3 clean_data.py
```

### Step 2 — Generate Date Dimension
```bash
python3 generate_dim_date.py
```

### Step 3 — Load into SQLite
```bash
python3 load_to_sqlite.py
```

### Step 4 — Run Queries
```bash
sqlite3 bluestock_mf.db < queries.sql
```

---

## 📊 Key Insights

- 🏆 **SIP inflows hit ₹31,002 Cr** in Dec 2025, with 17.17% YoY growth
- 📈 **64,320 NAV records** loaded after forward-filling weekends/holidays
- 🏙️ **Metro cities** dominate investor transactions
- 💡 **Direct plans** have expense ratios as low as 0.06% vs 1.64% for Regular plans
- 📉 **Large Cap** funds show most consistent 3-year returns

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Data cleaning & pipeline |
| Pandas | Data manipulation |
| SQLAlchemy | ORM-based DB loading |
| SQLite | Lightweight analytical warehouse |
| SQL | Analytical queries |
| Git + GitHub | Version control |

---

## 👤 Author

**Subhrakanta Behera**  
Bluestock Fintech Internship — Mutual Fund Analytics Track  
GitHub: [@Subhra1432](https://github.com/Subhra1432)
