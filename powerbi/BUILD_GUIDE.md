# Power BI Desktop implementation
This is a build-ready data, model and measure package, not a PBIX file. Desktop is not available in the current execution environment; DAX and Power BI layout must be exercised in Desktop before claiming verified Power BI output. The independent, working browser preview is a separate demonstration, not a Power BI screenshot.

## Import and model
1. In Power BI Desktop, import the four CSVs under data/ using Get data > Text/CSV. Name tables dim_date, dim_product, dim_market, fact_sales. In Power Query, set date fields to Date, IDs to Text and paise, units, year and month to Whole number. Close & Apply.
2. In Model view establish these active one-to-many relationships, single-direction dimension to fact:
   - dim_date[date] -> fact_sales[date]
   - dim_product[product_id] -> fact_sales[product_id]
   - dim_market[market_id] -> fact_sales[market_id]
   Remove any unintended auto-created relationships. Mark dim_date as the date table using its date column.
3. Create each measure in measures.dax separately. Format Revenue, Gross Profit and AOV in INR; Gross Margin as percentage (2 decimals); Orders and Units as whole numbers. Do not sum order counts across categories because orders can span categories. Money is stored in integer paise and divided by 100.
4. Import theme.json through the report view theme menu. Design a 16:9 report with KPI cards for Revenue, Gross Profit, Gross Margin, Orders and Average Order Value; a monthly revenue/profit line chart; category revenue and profit visual; region revenue bars; product table; year, region, category and channel slicers. Date axis sort ascending by year_month (YYYY-MM).
5. Add a prominent note: Original synthetic retail data — educational simulation; not actual company performance. All transactions are simulated completed sales, with no returns, tax or shipping; gross profit excludes operating expenses.

## Desktop acceptance checks
Without filters, compare against results/overview.csv:
- Revenue INR 4,851,739.95; gross profit INR 1,676,359.95; margin 34.55%.
- Orders 2,400; units 5,713; AOV INR 2,021.56 (rounded for display).
- Filter 2026: revenue INR 2,713,901.25; filter Electronics only: INR 2,553,192.45 and 1,057 distinct orders.
- Monthly total and region totals should reconcile to revenue. Cross-filter all charts; test clear filters and no-data combinations. Verify display at 1280x720.
- Save a local .pbix, reopen and retest. Export a screenshot for review only after real Desktop validation. Do not publish to Power BI Service unless explicitly approved.

Official references:
- https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-create-and-manage-relationships
- https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-dimensional-model-report
