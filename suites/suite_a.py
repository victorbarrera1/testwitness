import unittest
import testwitness as b
class SuiteA(unittest.TestCase):
 def test_shipping_under(self): self.assertEqual(b.shipping_fee(49.99),6)
 def test_shipping_boundary(self): self.assertEqual(b.shipping_fee(50),0)
 def test_discount_valid(self): self.assertEqual(b.discount(100,'SAVE10'),10)
 def test_discount_unknown(self): self.assertEqual(b.discount(100,'NOPE'),0)
 def test_quantity_min(self): self.assertTrue(b.quantity_allowed(1,4))
 def test_quantity_stock_edge(self): self.assertTrue(b.quantity_allowed(4,4))
 def test_tax_cent_rounding(self): self.assertEqual(b.tax(10.05,.1),1.01)
 def test_total(self): self.assertEqual(b.checkout_total(20,2,6,1.6),25.6)
 def test_coupon_normalize(self): self.assertEqual(b.parse_coupon(' save10 '),'SAVE10')
 def test_refund_full(self): self.assertEqual(b.refund_amount(20,20),0)
