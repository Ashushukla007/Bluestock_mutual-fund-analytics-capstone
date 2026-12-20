from sqlalchemy import create_engine
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DB_PATH = ROOT / 'bluestock_mf.db'

engine = create_engine(f"sqlite:///{DB_PATH}")

with engine.connect() as conn:
    print("Database connected Successfully!!")

print("Database path:", DB_PATH)
print("Database exists:", DB_PATH.exists())