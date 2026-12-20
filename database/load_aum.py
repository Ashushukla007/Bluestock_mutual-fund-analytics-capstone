import pandas as pd
from database.connection import engine

# Read performance dataset
performance = pd.read_csv(
    "data/processed/clean_performance.csv"
)

# Read fund dimension
funds = pd.read_sql(
    "SELECT fund_id, amfi_code FROM dim_fund",
    engine
)

# Match data types
performance["amfi_code"] = performance["amfi_code"].astype(str)
funds["amfi_code"] = funds["amfi_code"].astype(str)

# Map fund_id
performance = performance.merge(
    funds,
    on="amfi_code",
    how="left"
)

# Select required columns
fact_aum = performance[
    ["fund_id", "aum_crore"]
].copy()

# Load into database
fact_aum.to_sql(
    name="fact_aum",
    con=engine,
    if_exists="append",
    index=False
)

print("AUM data loaded successfully!")
print("Total records:", len(fact_aum))
print("Missing fund IDs:", fact_aum["fund_id"].isna().sum())
