# Global Fuel Prices and Taxation Trends – Tableau + SQL + Flask

Capstone project: analysis of petrol, diesel and LPG prices, tax percentages and Brent crude oil prices
for 84 countries / 7 regions (Jan 2020 – Apr 2026, 27,468 records, 10 attributes).

## Project structure
```
app/            Flask web app (embeds Tableau dashboard + story, SQL insights page)
data/           Put the downloaded dataset CSV here
scripts/        load_to_db.py  -> loads CSV into SQL database
sql/            create-table script and analysis queries
docs/           Tableau build guide, documentation draft, video script
tableau/        Put your .twbx workbook here (optional)
```

## Run locally
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt

# 1. Load data into the database (SQLite by default)
python scripts/load_to_db.py data/global_fuel_prices_Dataset.csv

# 2. Paste your Tableau Public URLs in app/config.py (DASHBOARD_URL, STORY_URL)

# 3. Start the app
cd app
python app.py                  # open http://127.0.0.1:5000
```
MySQL instead of SQLite: set `DATABASE_URL=mysql+pymysql://root:password@localhost:3306/fuel_db`
(create the DB first with `sql/01_create_table.sql`).

## Pages
| URL | Content |
|---|---|
| `/` | Problem statement and personas |
| `/dashboard` | Embedded Tableau dashboard |
| `/story` | Embedded Tableau story |
| `/insights` | SQL query results from the database |

## Tools
Tableau Public/Desktop, SQL (SQLite/MySQL), Python, Pandas, SQLAlchemy, Flask.
