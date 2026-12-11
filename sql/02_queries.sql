-- Data quality checks
SELECT COUNT(*) AS total_rows FROM fuel_prices;
SELECT COUNT(DISTINCT country) AS countries, COUNT(DISTINCT region) AS regions FROM fuel_prices;
SELECT MIN(date) AS first_date, MAX(date) AS last_date FROM fuel_prices;
SELECT SUM(petrol_usd_liter IS NULL) AS null_petrol, SUM(tax_percentage IS NULL) AS null_tax FROM fuel_prices;

-- KPI values (match the KPI cards)
SELECT ROUND(AVG(petrol_usd_liter),3) AS avg_petrol, ROUND(AVG(diesel_usd_liter),3) AS avg_diesel,
       ROUND(AVG(lpg_usd_liter),3) AS avg_lpg, ROUND(AVG(tax_percentage),2) AS avg_tax FROM fuel_prices;

-- Price by region
SELECT region, ROUND(AVG(petrol_usd_liter),3) AS petrol, ROUND(AVG(diesel_usd_liter),3) AS diesel,
       ROUND(AVG(lpg_usd_liter),3) AS lpg FROM fuel_prices GROUP BY region ORDER BY petrol DESC;

-- Top 5 most expensive and cheapest countries for petrol
SELECT country, ROUND(AVG(petrol_usd_liter),3) AS avg_petrol FROM fuel_prices GROUP BY country ORDER BY avg_petrol DESC LIMIT 5;
SELECT country, ROUND(AVG(petrol_usd_liter),3) AS avg_petrol FROM fuel_prices GROUP BY country ORDER BY avg_petrol ASC LIMIT 5;

-- Highest tax-paying nations
SELECT country, ROUND(AVG(tax_percentage),2) AS avg_tax FROM fuel_prices GROUP BY country ORDER BY avg_tax DESC LIMIT 5;

-- Yearly trend
SELECT year, ROUND(AVG(petrol_usd_liter),3) AS petrol, ROUND(AVG(diesel_usd_liter),3) AS diesel,
       ROUND(AVG(lpg_usd_liter),3) AS lpg, ROUND(AVG(brent_crude_oil_price),2) AS brent FROM fuel_prices GROUP BY year ORDER BY year;

-- Income level and subsidy level analysis
SELECT income_level, ROUND(AVG(petrol_usd_liter),3) AS petrol, ROUND(AVG(tax_percentage),2) AS tax FROM fuel_prices GROUP BY income_level;
SELECT subsidy_level, ROUND(AVG(petrol_usd_liter),3) AS petrol, ROUND(AVG(diesel_usd_liter),3) AS diesel FROM fuel_prices GROUP BY subsidy_level;
