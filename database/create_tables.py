from database.connection import engine
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT_DIR / "database" / "schema.sql"

with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

with engine.begin() as conn:
    for statement in schema.split(";"):
        if statement.strip():
            conn.exec_driver_sql(statement)

print("All tables created successfully!")