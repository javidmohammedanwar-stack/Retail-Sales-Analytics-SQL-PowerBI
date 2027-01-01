# Data dictionary and assumptions
The generator uses Python random.Random with seed 20270101 and a fixed 2025–2026 calendar. All product names are generic invented labels; customers, addresses, personal identifiers and actual client records are absent. Order and row IDs are arbitrary. Simulated demand deliberately increases for 2026 and Oct–Dec; regional and channel weights are also assumptions, not discoveries about real markets.

| Table | Grain / keys | Columns |
|---|---|---|
| dim_date | One row per date, date PK | date, year, month, year_month |
| dim_product | One row per product, product_id PK | product, category, price_paise, cost_paise |
| dim_market | One row per region/channel combination, market_id PK | region, channel |
| fact_sales | One order line, line_id PK | order_id, date, product_id, market_id, units, gross_paise, discount_paise, net_paise, cost_paise |

All monetary columns in integer INR paise (100 paise = ₹1). Net = gross − discount. Gross profit = net − merchandise cost. Margin = gross profit / net; AOV = net / distinct orders. If an order has multiple categories, it appears in each respective filtered category; category order counts are not additive. Zero denominators should display blank or not applicable. No returns/taxes/shipping/overhead or causal attribution. Region labels are broad artificial groups; not actual sales territories.
