"""Create a self-contained dashboard with line-level filters; no external assets."""
import csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/'data'/f'{name}.csv').open(encoding='utf-8') as f:return list(csv.DictReader(f))
p={r['product_id']:r for r in read('dim_product')};m={r['market_id']:r for r in read('dim_market')}
rows=[[r['order_id'],r['date'][:7],m[r['market_id']]['region'],m[r['market_id']]['channel'],p[r['product_id']]['category'],p[r['product_id']]['product'],int(r['units']),int(r['net_paise']),int(r['cost_paise'])] for r in read('fact_sales')]
template=(ROOT/'src/dashboard_template.html').read_text()
(ROOT/'dashboard.html').write_text(template.replace('/*DATA_PLACEHOLDER*/',json.dumps(rows,separators=(',',':'))),encoding='utf-8')
