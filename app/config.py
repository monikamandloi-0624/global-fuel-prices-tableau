import os

# 1) After publishing to Tableau Public, paste your URLs here (or set as environment variables).
#    Format: https://public.tableau.com/views/<WorkbookName>/<SheetName>
DASHBOARD_URL = os.environ.get(
    "DASHBOARD_URL",
    "https://public.tableau.com/views/Global_Fuel_Prices_Dashboard_17965747411010/Dashboard1",
)
STORY_URL = os.environ.get(
    "STORY_URL",
    "https://public.tableau.com/views/Global_Fuel_Prices_story/Story1",
)

# 2) Database used by the "SQL Insights" page.
#    Default = local SQLite file created by scripts/load_to_db.py
#    MySQL example: mysql+pymysql://root:password@localhost:3306/fuel_db
#DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///fuel.db")
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///" + os.path.join(_ROOT, "fuel.db"))