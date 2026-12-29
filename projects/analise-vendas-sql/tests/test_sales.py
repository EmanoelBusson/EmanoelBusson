import unittest
from run import build_db

class SalesTests(unittest.TestCase):
    def setUp(self):
        self.db = build_db()

    def tearDown(self):
        self.db.close()

    def test_excludes_canceled_orders(self):
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM order_totals").fetchone()[0], 10)
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM completed_items WHERE order_id IN (3,8)").fetchone()[0], 0)

    def test_ticket_uses_orders(self):
        orders, revenue, ticket, canceled, pct = self.db.execute("SELECT * FROM kpis").fetchone()
        self.assertEqual(revenue, 4948.0)
        self.assertEqual(ticket, 494.8)
        self.assertEqual(ticket, round(revenue / orders, 2))
        self.assertEqual(canceled, 2)
        self.assertAlmostEqual(pct, 16.67, places=2)

    def test_reconciliation(self):
        total = self.db.execute("SELECT revenue_brl FROM kpis").fetchone()[0]
        for view in ["monthly_sales", "category_sales", "channel_sales", "regional_sales"]:
            self.assertAlmostEqual(total, self.db.execute(f"SELECT SUM(revenue_brl) FROM {view}").fetchone()[0])

    def test_first_month_has_no_growth(self):
        self.assertIsNone(self.db.execute("SELECT change_pct FROM monthly_sales ORDER BY month LIMIT 1").fetchone()[0])

if __name__ == "__main__":
    unittest.main()
