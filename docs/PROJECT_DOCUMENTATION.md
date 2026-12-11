# Project Documentation – Global Fuel Prices and Taxation Trends
(Copy this into your college/Skillwallet template. Replace [brackets] with your details.)

**Team / Student:** [Name]   **Program:** Data Analytics with Tableau   **Date:** [date]

## 1. Introduction
Fuel prices and taxation vary greatly across countries. This project analyses petrol, diesel and LPG prices,
Brent crude oil prices and tax percentages for 84 countries in 7 regions from January 2020 to April 2026
(27,468 records, 10 attributes) and presents the findings through Tableau dashboards, a data story and a Flask web app.

## 2. Problem Statement
How do fuel prices, taxes and subsidies differ across regions and income levels, and how have they changed over time,
so that policy makers, supply-chain managers and researchers can take evidence-based decisions?

## 3. Business Scenarios
1. Dr. Sarah Mitchell – energy policy consultant (tax & subsidy comparison).
2. Marcus Thompson – supply-chain manager (price volatility, procurement, regional costs).
3. Prof. Elena Rodriguez – energy economics researcher (income level vs. taxation, subsidy impact).

## 4. Technical Architecture
CSV dataset → SQL database (SQLite/MySQL) → Tableau (CSV/DB connection) → Dashboard + Story → Tableau Public → Flask web app (embed).
Requirements: Tableau Desktop/Public, Python 3.10+, Flask, pandas, SQLAlchemy, Chrome/Edge.

## 5. Data Collection & Extraction
* Source: Skillwallet project dataset (global energy sources and international databases).
* Attributes (10): Date, Country, Region, Income Level, Subsidy Level, Petrol/Diesel/LPG price (USD per litre), Brent crude oil price, Tax percentage.
* Stored in a SQL table `fuel_prices` using `scripts/load_to_db.py`.
* SQL operations performed: row counts, null checks, group-by averages, top-N queries (see `sql/02_queries.sql`).
* Connected to Tableau [via text file connection / MySQL connector].

## 6. Data Preparation
Data-quality validation (no missing values), date standardisation, outlier check on prices and tax rates,
region mapping validation (7 regions), chronological ordering, categorical standardisation (Income Level, Subsidy Level, Region).
Calculated fields created: [number and names].

## 7. Data Visualizations ([N] unique visualizations)
KPI cards; petrol and diesel geospatial heat maps; trend lines for petrol, diesel, LPG, Brent crude;
pie chart of average tax % by region; bar chart of highest tax-paying nations; bar chart of fuel prices for top 3 countries;
[income-level and subsidy-level charts]. Add a screenshot and 2–3 lines of insight under each.

## 8. Dashboard
Light-blue background with navy text; KPI row, maps, trends and tax charts; filters: Country, Measure, Year, Region, Income Level, Subsidy Level.
Responsive layouts for desktop, tablet and phone (Device Preview). [screenshots]

## 9. Story (7 scenes)
Introduction, Geographic Disparity, Temporal Trends, Taxation Policy, Economic Impact, Subsidy Assessment, Conclusions & Recommendations. [screenshots]

## 10. Performance Testing
Data rendered: 27,468 rows × 10 columns (~2.7 MB); filters used: [n]; calculated fields: [n]; visualizations: [n].
Performance recording results: [screenshot / observations].

## 11. Web Integration (Flask)
Published the workbook to Tableau Public; embedded the dashboard and story with the Tableau Embedding API
(`<tableau-viz>`) in Flask pages `/dashboard` and `/story`; additional `/insights` page runs live SQL queries.

## 12. Key Insights  [fill from your own dashboard]
* Highest / lowest average petrol price regions: [..]
* Trend 2020–2026 for petrol, diesel, LPG vs Brent crude: [..]
* Highest-taxed countries and average tax %: [..]
* Income level vs price/tax pattern: [..]
* Effect of subsidies on prices: [..]

## 13. Conclusion & Future Scope
Summarise findings and recommendations; future scope: forecasting prices, adding CO₂/economic indicators, real-time data feeds.

## 14. Links
GitHub: [link]   Demo video: [link]   Tableau Public: [link]
