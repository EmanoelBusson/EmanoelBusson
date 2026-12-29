import unittest
from run import generate, validate, metrics, sql_metrics
class LogisticsTests(unittest.TestCase):
    def test_dataset(self):
        rows=generate()
        validate(rows)
        self.assertEqual(len(rows),150)
        self.assertEqual(rows,generate())
    def test_sql_parity(self):
        rows=generate()
        for subset in [rows,[],[r for r in rows if r['region']=='Sul'],[r for r in rows if r['status']=='Pendente']]:
            self.assertEqual(metrics(subset),sql_metrics(subset))
    def test_reconciliation(self):
        k=metrics(generate())
        self.assertEqual(k['orders'],k['delivered']+k['pending']+k['canceled'])
        self.assertEqual(k['delivered'],k['on_time']+k['late'])
        self.assertLessEqual(k['otif_count'],k['on_time'])
    def test_duplicate(self):
        rows=generate()
        with self.assertRaises(ValueError): validate(rows+[rows[0]])
    def test_invalid_qty(self):
        rows=generate()
        rows[0]['delivered_qty']=999
        with self.assertRaises(ValueError): validate(rows)
    def test_empty(self):
        self.assertIsNone(metrics([])['otif_pct'])
if __name__=='__main__': unittest.main()
