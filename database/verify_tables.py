# from database.connection import engine

# with engine.connect() as conn:

#     tables = [
#         "dim_fund",
#         "dim_date",
#         "fact_nav",
#         "fact_transactions",
#         "fact_performance",
#         "fact_aum"
#     ]

#     for table in tables:
#         print(f"\nTABLE: {table}")

#         result = conn.exec_driver_sql(
#             f"PRAGMA table_info({table})"
#         )

#         for column in result.fetchall():
#             print(column)
from database.connection import engine

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

with engine.connect() as conn:
    for table in tables:
        result = conn.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table}"
        )
        print(table, ":", result.scalar())


from database.connection import engine

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

with engine.connect() as conn:
    for table in tables:
        print(f"\nTABLE: {table}")

        result = conn.exec_driver_sql(
            f"PRAGMA table_info({table})"
        )

        for column in result.fetchall():
            print(column)