import pandas as pd
from database.connection import engine

# Read dates from both datasets
nav = pd.read_csv("data/processed/clean_nav.csv")
transactions = pd.read_csv("data/processed/clean_transactions.csv")

# Combine dates
dates = pd.concat([
    nav["date"],
    transactions["transaction_date"]
])

# Convert into datetime format
dates = pd.to_datetime(dates)

# Create date dataframe
date_df = pd.DataFrame({
    "full_date": dates.drop_duplicates()
})

# Extract date components
date_df["day"] = date_df["full_date"].dt.day
date_df["month"] = date_df["full_date"].dt.month
date_df["year"] = date_df["full_date"].dt.year
date_df["quarter"] = date_df["full_date"].dt.quarter

# Sort dates
date_df = date_df.sort_values("full_date")

# Load into database
date_df.to_sql(
    name="dim_date",
    con=engine,
    if_exists="append",
    index=False
)

print("Dates loaded successfully!")
print("Total unique dates:", len(date_df))
