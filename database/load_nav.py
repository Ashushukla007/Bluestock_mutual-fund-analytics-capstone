import pandas as pd
from database.connection import engine

# Read NAV data
nav = pd.read_csv("data/processed/clean_nav.csv")

# Read dimension tables
funds = pd.read_sql("SELECT fund_id, amfi_code FROM dim_fund", engine)
dates = pd.read_sql("SELECT date_id, full_date FROM dim_date", engine)

# Match data types
nav["amfi_code"] = nav["amfi_code"].astype(str)
funds["amfi_code"] = funds["amfi_code"].astype(str)

nav["date"] = pd.to_datetime(nav["date"])
dates["full_date"] = pd.to_datetime(dates["full_date"])

# Map fund_id
nav = nav.merge(funds, on="amfi_code", how="left")

# Map date_id
nav = nav.merge(
    dates,
    left_on="date",
    right_on="full_date",
    how="left"
)

# Select required columns
fact_nav = nav[["fund_id", "date_id", "nav"]].copy()

# Load into database
fact_nav.to_sql(
    name="fact_nav",
    con=engine,
    if_exists="append",
    index=False
)

print("NAV data loaded successfully!")
print("Total NAV records:", len(fact_nav))
print("Missing fund IDs:", fact_nav["fund_id"].isna().sum())
print("Missing date IDs:", fact_nav["date_id"].isna().sum())