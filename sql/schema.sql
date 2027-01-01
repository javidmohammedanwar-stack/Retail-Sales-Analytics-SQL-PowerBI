PRAGMA foreign_keys=ON;
CREATE TABLE dim_date (
 date TEXT PRIMARY KEY, year INTEGER NOT NULL, month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
 year_month TEXT NOT NULL
);
CREATE TABLE dim_product (
 product_id TEXT PRIMARY KEY, product TEXT NOT NULL, category TEXT NOT NULL,
 price_paise INTEGER NOT NULL CHECK(price_paise>0), cost_paise INTEGER NOT NULL CHECK(cost_paise>=0)
);
CREATE TABLE dim_market (
 market_id TEXT PRIMARY KEY, region TEXT NOT NULL, channel TEXT NOT NULL, UNIQUE(region,channel)
);
CREATE TABLE fact_sales (
 line_id TEXT PRIMARY KEY, order_id TEXT NOT NULL, date TEXT NOT NULL REFERENCES dim_date(date),
 product_id TEXT NOT NULL REFERENCES dim_product(product_id), market_id TEXT NOT NULL REFERENCES dim_market(market_id),
 units INTEGER NOT NULL CHECK(units>0), gross_paise INTEGER NOT NULL CHECK(gross_paise>=0),
 discount_paise INTEGER NOT NULL CHECK(discount_paise BETWEEN 0 AND gross_paise),
 net_paise INTEGER NOT NULL CHECK(net_paise=gross_paise-discount_paise), cost_paise INTEGER NOT NULL CHECK(cost_paise>=0)
);
CREATE INDEX idx_fact_date ON fact_sales(date);
CREATE INDEX idx_fact_market ON fact_sales(market_id);
CREATE INDEX idx_fact_product ON fact_sales(product_id);
CREATE VIEW sales AS
SELECT f.*, d.year,d.month,d.year_month,p.product,p.category,m.region,m.channel,
       f.net_paise-f.cost_paise AS profit_paise
FROM fact_sales f JOIN dim_date d ON d.date=f.date
JOIN dim_product p ON p.product_id=f.product_id
JOIN dim_market m ON m.market_id=f.market_id;
