-- name: overview
SELECT COUNT(DISTINCT order_id) AS orders, COUNT(*) AS lines, SUM(units) AS units,
 SUM(gross_paise) AS gross_paise, SUM(discount_paise) AS discount_paise,
 SUM(net_paise) AS revenue_paise, SUM(cost_paise) AS cost_paise, SUM(profit_paise) AS profit_paise,
 ROUND(100.0*SUM(profit_paise)/NULLIF(SUM(net_paise),0),2) AS margin_pct,
 ROUND(1.0*SUM(net_paise)/NULLIF(COUNT(DISTINCT order_id),0),2) AS aov_paise
FROM sales;
-- name: monthly
SELECT year_month, COUNT(DISTINCT order_id) AS orders, SUM(net_paise) AS revenue_paise,
 SUM(profit_paise) AS profit_paise FROM sales GROUP BY year_month ORDER BY year_month;
-- name: regions
SELECT region, COUNT(DISTINCT order_id) AS orders, SUM(net_paise) AS revenue_paise,
 SUM(profit_paise) AS profit_paise, ROUND(100.0*SUM(profit_paise)/NULLIF(SUM(net_paise),0),2) AS margin_pct
FROM sales GROUP BY region ORDER BY revenue_paise DESC,region;
-- name: categories
SELECT category, COUNT(DISTINCT order_id) AS orders, SUM(net_paise) AS revenue_paise,
 SUM(profit_paise) AS profit_paise, ROUND(100.0*SUM(profit_paise)/NULLIF(SUM(net_paise),0),2) AS margin_pct
FROM sales GROUP BY category ORDER BY revenue_paise DESC,category;
-- name: channels
SELECT channel, COUNT(DISTINCT order_id) AS orders, SUM(net_paise) AS revenue_paise,
 SUM(profit_paise) AS profit_paise FROM sales GROUP BY channel ORDER BY revenue_paise DESC,channel;
-- name: products
SELECT product,category, SUM(units) AS units,SUM(net_paise) AS revenue_paise,
 SUM(profit_paise) AS profit_paise FROM sales GROUP BY product,category ORDER BY revenue_paise DESC,product;
-- name: year_comparison
WITH annual AS (SELECT year,SUM(net_paise) AS revenue_paise,SUM(profit_paise) AS profit_paise
 FROM sales GROUP BY year), prior AS (SELECT *,LAG(revenue_paise) OVER(ORDER BY year) AS previous_revenue_paise FROM annual)
SELECT *,ROUND(100.0*(revenue_paise-previous_revenue_paise)/NULLIF(previous_revenue_paise,0),2) AS revenue_yoy_pct
FROM prior ORDER BY year;
-- name: regional_rank
WITH totals AS (SELECT region,category,SUM(net_paise) AS revenue_paise FROM sales GROUP BY region,category)
SELECT *,DENSE_RANK() OVER(PARTITION BY region ORDER BY revenue_paise DESC) AS category_rank
FROM totals ORDER BY region,category_rank,category;
