-- MySQL: create database and table (optional - load_to_db.py can also create it)
CREATE DATABASE IF NOT EXISTS fuel_db;
USE fuel_db;

CREATE TABLE IF NOT EXISTS fuel_prices (
    date                  DATE,
    country               VARCHAR(80),
    region                VARCHAR(50),
    income_level          VARCHAR(30),
    subsidy_level         VARCHAR(30),
    petrol_usd_liter      DECIMAL(8,4),
    diesel_usd_liter      DECIMAL(8,4),
    lpg_usd_liter         DECIMAL(8,4),
    brent_crude_oil_price DECIMAL(8,2),
    tax_percentage        DECIMAL(6,2),
    year                  INT
);
-- Then: python scripts/load_to_db.py data/<file>.csv --append
