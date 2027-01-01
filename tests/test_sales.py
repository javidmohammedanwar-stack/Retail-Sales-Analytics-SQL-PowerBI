import sqlite3, unittest
from src.build import generate,load,analyse
class SalesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tables=generate(); cls.db=sqlite3.connect(':memory:'); load(cls.db,cls.tables); cls.results=analyse(cls.db)
    @classmethod
    def tearDownClass(cls):cls.db.close()
    def test_reproducibility(self):self.assertEqual(self.tables,generate())
    def test_order_line_grain(self):
        rows=self.tables['fact_sales']
        self.assertEqual(len({r[0] for r in rows}),len(rows));self.assertEqual(len({r[1] for r in rows}),2400)
        self.assertGreater(len(rows),2400)
    def test_keys(self):self.assertEqual(self.db.execute('PRAGMA foreign_key_check').fetchall(),[])
    def test_order_consistency(self):
        self.assertEqual(self.db.execute('SELECT order_id FROM fact_sales GROUP BY order_id HAVING COUNT(DISTINCT date)>1 OR COUNT(DISTINCT market_id)>1').fetchall(),[])
    def test_accounting_and_independent_totals(self):
        rows=self.tables['fact_sales']; k=self.results['overview']['rows'][0]
        self.assertTrue(all(r[6]-r[7]==r[8] for r in rows))
        self.assertEqual(k['revenue_paise'],sum(r[8] for r in rows));self.assertEqual(k['profit_paise'],sum(r[8]-r[9] for r in rows))
        self.assertEqual(k['orders'],len({r[1] for r in rows}));self.assertEqual(k['units'],sum(r[5] for r in rows))
        self.assertEqual(k['margin_pct'],round(100*k['profit_paise']/k['revenue_paise'],2))
        self.assertAlmostEqual(k['aov_paise'],k['revenue_paise']/k['orders'],places=2)
    def test_reconciliations(self):
        k=self.results['overview']['rows'][0]
        for name in ('monthly','regions','categories','channels','products','year_comparison'):
            self.assertEqual(sum(r['revenue_paise'] for r in self.results[name]['rows']),k['revenue_paise'])
            self.assertEqual(sum(r['profit_paise'] for r in self.results[name]['rows']),k['profit_paise'])
        self.assertEqual(len(self.results['monthly']['rows']),24)
    def test_category_filter(self):
        p={r[0]:r[2] for r in self.tables['dim_product']}; expected=[r for r in self.tables['fact_sales'] if p[r[3]]=='Electronics']
        actual=self.db.execute("SELECT COUNT(DISTINCT order_id),SUM(net_paise) FROM sales WHERE category='Electronics'").fetchone()
        self.assertEqual(actual,(len({r[1] for r in expected}),sum(r[8] for r in expected)))
    def test_year_over_year(self):
        a,b=self.results['year_comparison']['rows']; self.assertIsNone(a['revenue_yoy_pct'])
        self.assertAlmostEqual(b['revenue_yoy_pct'],round(100*(b['revenue_paise']/a['revenue_paise']-1),2))
if __name__=='__main__':unittest.main()
