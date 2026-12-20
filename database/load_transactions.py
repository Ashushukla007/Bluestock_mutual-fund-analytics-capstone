import pandas as pd
from database.connection import engine

# Read transaction data
transactions = pd.read_csv(
    "data/processed/clean_transactions.csv"
)

# Read dimension tables
funds = pd.read_sql(
    "SELECT fund_id, amfi_code FROM dim_fund", engine
)

dates = pd.read_sql(
    "SELECT date_id, full_date FROM dim_date", engine
)

# Standardize mapping columns
transactions["amfi_code"] = transactions["amfi_code"].astype(str)
funds["amfi_code"] = funds["amfi_code"].astype(str)

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
)
dates["full_date"] = pd.to_datetime(dates["full_date"])

# Map fund_id
transactions = transactions.merge(
    funds, on="amfi_code", how="left"
)

# Map date_id
transactions = transactions.merge(
    dates,
    left_on="transaction_date",
    right_on="full_date",
    how="left"
)

# Select database columns
fact_transactions = transactions[
    [
        "investor_id",
        "fund_id",
        "date_id",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status"
    ]
].copy()

# Load into database
fact_transactions.to_sql(
    name="fact_transactions",
    con=engine,
    if_exists="append",
    index=False
)

print("Transactions loaded successfully!")
print("Total records:", len(fact_transactions))
print("Missing fund IDs:", fact_transactions["fund_id"].isna().sum())
print("Missing date IDs:", fact_transactions["date_id"].isna().sum())