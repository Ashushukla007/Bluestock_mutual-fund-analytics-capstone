# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This project analyzes mutual fund NAV history, investor transactions, scheme performance, and Assets Under Management (AUM).

The database uses a relational star-schema structure implemented in SQLite.

**Database:** `bluestock_mf.db`

**Tables:**
- `dim_fund`
- `dim_date`
- `fact_nav`
- `fact_transactions`
- `fact_performance`
- `fact_aum`

---

## 2. Dimension Tables

### 2.1 dim_fund

Stores descriptive information about mutual fund schemes.

| Column | Data Type | Description |
|---|---|---|
| fund_id | INTEGER | Unique primary key for each fund |
| amfi_code | TEXT | AMFI scheme identification code |
| fund_name | TEXT | Name of the mutual fund scheme |
| fund_house | TEXT | Asset management company managing the fund |
| category | TEXT | Mutual fund category |
| plan | TEXT | Direct or Regular plan |

**Primary Key:** `fund_id`

**Unique Key:** `amfi_code`

### 2.2 dim_date

Stores calendar information for NAV and transaction dates.

| Column | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Unique primary key for each date |
| full_date | DATE | Complete calendar date |
| day | INTEGER | Day of the month |
| month | INTEGER | Month number (1–12) |
| year | INTEGER | Calendar year |
| quarter | INTEGER | Calendar quarter (1–4) |

**Primary Key:** `date_id`

**Unique Key:** `full_date`

---

## 3. Fact Tables

### 3.1 fact_nav

Stores historical Net Asset Value (NAV) observations for mutual funds.

| Column | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique NAV record identifier |
| fund_id | INTEGER | Reference to dim_fund |
| date_id | INTEGER | Reference to dim_date |
| nav | REAL | Net Asset Value of the fund |

**Primary Key:** `nav_id`

**Foreign Keys:** `fund_id`, `date_id`

### 3.2 fact_transactions

Stores investor transaction information.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction identifier |
| investor_id | TEXT | Investor identification |
| fund_id | INTEGER | Reference to dim_fund |
| date_id | INTEGER | Reference to dim_date |
| transaction_type | TEXT | SIP, Lumpsum, or Redemption |
| amount_inr | REAL | Transaction amount in Indian Rupees |
| state | TEXT | Investor's state |
| city | TEXT | Investor's city |
| city_tier | TEXT | Classification of city tier |
| age_group | TEXT | Investor's age group |
| gender | TEXT | Investor's gender |
| annual_income_lakh | REAL | Annual income in lakh rupees |
| payment_mode | TEXT | Mode used for payment |
| kyc_status | TEXT | Investor KYC verification status |

**Primary Key:** `transaction_id`

**Foreign Keys:** `fund_id`, `date_id`

### 3.3 fact_performance

Stores mutual fund performance and risk metrics.

| Column | Data Type | Description |
|---|---|---|
| performance_id | INTEGER | Unique performance record identifier |
| fund_id | INTEGER | Reference to dim_fund |
| return_1yr_pct | REAL | One-year fund return (%) |
| return_3yr_pct | REAL | Three-year fund return (%) |
| return_5yr_pct | REAL | Five-year fund return (%) |
| benchmark_3yr_pct | REAL | Three-year benchmark return (%) |
| alpha | REAL | Excess risk-adjusted return measure |
| beta | REAL | Measure of market sensitivity |
| sharpe_ratio | REAL | Risk-adjusted return using total volatility |
| sortino_ratio | REAL | Risk-adjusted return using downside volatility |
| std_dev_ann_pct | REAL | Annualized standard deviation (%) |
| max_drawdown_pct | REAL | Maximum observed peak-to-trough decline (%) |
| expense_ratio_pct | REAL | Annual expense ratio (%) |
| morningstar_rating | INTEGER | Morningstar rating |
| risk_grade | TEXT | Risk classification |

**Primary Key:** `performance_id`

**Foreign Key:** `fund_id`

### 3.4 fact_aum

Stores Assets Under Management information for mutual funds.

| Column | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Unique AUM record identifier |
| fund_id | INTEGER | Reference to dim_fund |
| aum_crore | REAL | Assets Under Management in crore rupees |

**Primary Key:** `aum_id`

**Foreign Key:** `fund_id`

---

## 4. Database Relationships

The database follows a star-schema-inspired design.

- `dim_fund` connects to all four fact tables through `fund_id`.
- `dim_date` connects to `fact_nav` and `fact_transactions` through `date_id`.
- `fact_performance` and `fact_aum` contain one record per fund in the current dataset.

---

## 5. Data Sources

| Dataset | Description |
|---|---|
| clean_nav.csv | Historical NAV records |
| clean_transactions.csv | Investor transaction records |
| clean_performance.csv | Fund performance and AUM metrics |

All datasets are stored in the `data/processed/` directory.

---

## 6. Database Record Counts

| Table | Records |
|---|---:|
| dim_fund | 40 |
| dim_date | 1,296 |
| fact_nav | 46,000 |
| fact_transactions | 32,778 |
| fact_performance | 40 |
| fact_aum | 40 |
| **Total** | **80,194** |

---

## 7. Tools and Technologies

- Python
- Pandas
- SQLite
- SQLAlchemy
- SQL
- Git and GitHub

---

## 8. Analytical Objectives

The database supports analysis of:

1. Top mutual funds by AUM.
2. Monthly NAV trends.
3. Year-wise SIP investment trends.
4. State-wise investor transactions.
5. Expense ratio comparisons.
6. Fund return comparisons.
7. Transaction type distribution.
8. Investor distribution across funds.
9. Monthly transaction trends.
10. Fund performance against benchmarks.