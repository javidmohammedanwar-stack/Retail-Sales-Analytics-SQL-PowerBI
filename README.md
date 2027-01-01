# Retail Sales Analytics | SQL & Power BI build kit

An independent educational business intelligence project for an aspiring data analyst. A simulated retail company requires a reliable view of sales, profitability, regional and category performance. This project is an original, AI-assisted implementation — separate from DataMites/FicZon coursework and any private company or student records.

[Open the offline dashboard](dashboard.html) locally after downloading the repository. GitHub does not run HTML files in its standard file viewer. This is a working independent HTML dashboard, **not a Power BI report or published service**. The Power BI Desktop build guide, CSV data, DAX measures and theme are supplied; a real PBIX and Desktop validation remain pending.

## Project workflow

Synthetic order generator → relational schema (SQLite) → validated SQL analysis → CSV exports and KPI tests → offline interactive dashboard → Power BI Desktop reconstruction.

## Key findings (simulation only)

| KPI | All simulated data |
|---|---:|
| Net revenue | ₹4,851,739.95 |
| Gross profit | ₹1,676,359.95 |
| Gross margin | 34.55% |
| Distinct orders | 2,400 |
| Units | 5,713 |
| Average order value | ₹2,021.56 |

- South has the highest simulated revenue (₹1,815,810.25). Investigate its product/channel mix before proposing action.
- Electronics leads simulated revenue (₹2,553,192.45) but margin is 26.38%, below Stationery (52.24%). In a real business, investigate sourcing and discount trade-offs before acting.
- Simulated 2026 revenue grew 26.95% versus 2025. The generator deliberately gives 2026 and year-end dates more weight; the result illustrates analysis, not organic growth or a causal finding.

## Reproduce (no external dependencies)
Requires Python 3.12; SQLite is bundled with Python. From repository root:

```bash
python src/build.py
python -m unittest discover -s tests -v
python src/build_dashboard.py
```

Open dashboard.html locally in a modern browser. Select year, region, channel or category to update KPI cards and charts. Use reset to restore the baseline. SQL uses SQLite syntax (including LAG and DENSE_RANK), not MySQL-specific syntax. See [SQL](sql/analysis.sql), [data dictionary](docs/DATA_DICTIONARY.md), [Power BI build guide](powerbi/BUILD_GUIDE.md) and [results](results/metrics.json).

## Evidence and limitations
Eight automated local tests validate keys, grain, same-order date/market, accounting, independent totals, grouped reconciliation, filtering, annual comparison and determinism. GitHub Actions workflow prepared; remote CI not run until publication. Data is entirely simulated; no real customer records, credentials, trained models or private code. No claims about actual companies. DAX and PBIX require Desktop verification.

Original implementation and documentation: [MIT](LICENSE). Generated synthetic CSVs in data/: [CC0 1.0 Universal](data/LICENSE-CC0-1.0.txt). No external datasets or coursework are included.
