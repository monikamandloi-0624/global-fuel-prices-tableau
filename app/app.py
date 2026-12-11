from flask import Flask, render_template
from sqlalchemy import create_engine, text
import config

app = Flask(__name__)
engine = create_engine(config.DATABASE_URL)

INSIGHT_QUERIES = {
    "Average fuel prices by region (USD/litre)": """
        SELECT region,
               ROUND(AVG(petrol_usd_liter), 3) AS avg_petrol,
               ROUND(AVG(diesel_usd_liter), 3) AS avg_diesel,
               ROUND(AVG(lpg_usd_liter), 3)    AS avg_lpg
        FROM fuel_prices GROUP BY region ORDER BY avg_petrol DESC""",
    "Top 5 highest-taxed countries": """
        SELECT country, ROUND(AVG(tax_percentage), 2) AS avg_tax_pct
        FROM fuel_prices GROUP BY country ORDER BY avg_tax_pct DESC LIMIT 5""",
    "Yearly average petrol & diesel price": """
        SELECT year,
               ROUND(AVG(petrol_usd_liter), 3) AS avg_petrol,
               ROUND(AVG(diesel_usd_liter), 3) AS avg_diesel
        FROM fuel_prices GROUP BY year ORDER BY year""",
    "Income level vs fuel price and tax": """
        SELECT income_level,
               ROUND(AVG(petrol_usd_liter), 3) AS avg_petrol,
               ROUND(AVG(tax_percentage), 2)   AS avg_tax_pct
        FROM fuel_prices GROUP BY income_level ORDER BY avg_petrol DESC""",
    "Subsidy level vs fuel price": """
        SELECT subsidy_level,
               ROUND(AVG(petrol_usd_liter), 3) AS avg_petrol,
               ROUND(AVG(diesel_usd_liter), 3) AS avg_diesel
        FROM fuel_prices GROUP BY subsidy_level ORDER BY avg_petrol DESC""",
}


def run_query(sql):
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        cols = list(result.keys())
        rows = [list(r) for r in result.fetchall()]
    return cols, rows


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", url=config.DASHBOARD_URL)


@app.route("/story")
def story():
    return render_template("story.html", url=config.STORY_URL)


@app.route("/insights")
def insights():
    results, error = [], None
    try:
        for title, sql in INSIGHT_QUERIES.items():
            cols, rows = run_query(sql)
            results.append({"title": title, "cols": cols, "rows": rows})
    except Exception as exc:  # DB not loaded yet
        error = f"Database not ready: {exc}. Run scripts/load_to_db.py first."
    return render_template("insights.html", results=results, error=error)


if __name__ == "__main__":
    app.run(debug=True)
