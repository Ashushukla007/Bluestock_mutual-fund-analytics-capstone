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

# Load performance metrics
fact_performance = performance[
    [
        "fund_id",
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct",
        "benchmark_3yr_pct",
        "alpha",
        "beta",
        "sharpe_ratio",
        "sortino_ratio",
        "std_dev_ann_pct",
        "max_drawdown_pct",
        "expense_ratio_pct",
        "morningstar_rating",
        "risk_grade"
    ]
].copy()

fact_performance.to_sql(
    name="fact_performance",
    con=engine,
    if_exists="append",
    index=False
)

print("Performance data loaded successfully!")
print("Total records:", len(fact_performance))
print("Missing fund IDs:", fact_performance["fund_id"].isna().sum())