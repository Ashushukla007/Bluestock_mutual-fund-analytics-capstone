import pandas as pd
from database.connection import engine

# Read performance dataset
df = pd.read_csv("data/processed/clean_performance.csv")

# Select required columns
fund_df = df[
    ["amfi_code", "scheme_name", "fund_house", "category", "plan"]
].copy()

# Rename columns according to database schema
fund_df.rename(
    columns={"scheme_name": "fund_name"},
    inplace=True
)

# Remove duplicate funds
fund_df.drop_duplicates(subset=["amfi_code"], inplace=True)

# Insert into dim_fund
fund_df.to_sql(
    name="dim_fund",
    con=engine,
    if_exists="append",
    index=False
)

print("Funds loaded successfully!")
print("Total funds:", len(fund_df))
