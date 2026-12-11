"""Load the fuel-prices CSV into a SQL database (SQLite by default, MySQL optional).

Usage:
    python scripts/load_to_db.py data/global_fuel_prices_Dataset.csv
    DATABASE_URL="mysql+pymysql://root:pwd@localhost:3306/fuel_db" python scripts/load_to_db.py <csv>
Add --append to insert into a table you created manually with sql/01_create_table.sql.
"""
import os, re, sys
import pandas as pd
from sqlalchemy import create_engine, text

args = [a for a in sys.argv[1:] if not a.startswith("--")]
append = "--append" in sys.argv
csv_path = args[0] if args else "data/global_fuel_prices_Dataset.csv"
#db_url = os.environ.get("DATABASE_URL", "sqlite:///fuel.db")
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_url = os.environ.get("DATABASE_URL", "sqlite:///" + os.path.join(_ROOT, "fuel.db"))

df = pd.read_csv(csv_path)
df.columns = [re.sub(r"[^0-9a-z]+", "_", c.strip().lower()).strip("_") for c in df.columns]
print("Columns found:", list(df.columns))


def find(*keys):
    for c in df.columns:
        if any(k in c for k in keys):
            return c
    sys.exit(f"Could not find a column containing any of {keys}. Rename it in the CSV.")


mapping = {
    find("date"): "date",
    find("country"): "country",
    find("region"): "region",
    find("income"): "income_level",
    find("subsidy"): "subsidy_level",
    find("petrol"): "petrol_usd_liter",
    find("diesel"): "diesel_usd_liter",
    find("lpg"): "lpg_usd_liter",
    find("brent", "crude"): "brent_crude_oil_price",
    find("tax"): "tax_percentage",
}
df = df.rename(columns=mapping)[list(mapping.values())]
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
df["year"] = df["date"].dt.year
df["date"] = df["date"].dt.strftime("%Y-%m-%d")

print("Rows:", len(df), "| Missing values:", int(df.isna().sum().sum()),
      "| Countries:", df["country"].nunique(), "| Regions:", df["region"].nunique())

engine = create_engine(db_url)
df.to_sql("fuel_prices", engine, if_exists="append" if append else "replace",
          index=False, chunksize=2000)
with engine.connect() as conn:
    n = conn.execute(text("SELECT COUNT(*) FROM fuel_prices")).scalar()
print(f"Loaded. fuel_prices now has {n} rows in {db_url}")
