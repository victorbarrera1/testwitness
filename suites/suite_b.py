import unittest
import testwitness as b
class SuiteB(unittest.TestCase):
 def test_shipping_zero(self): self.assertEqual(b.shipping_fee(0),6)
 def test_shipping_above(self): self.assertEqual(b.shipping_fee(75),0)
 def test_discount_decimal(self): self.assertEqual(b.discount(19.95,'SAVE10'),2.0)
 def test_discount_case_sensitive(self): self.assertEqual(b.discount(80,'save10'),0)
 def test_quantity_too_many(self): self.assertFalse(b.quantity_allowed(5,4))
 def test_quantity_zero(self): self.assertFalse(b.quantity_allowed(0,4))
 def test_tax_zero_rate(self): self.assertEqual(b.tax(42.75,0),0)
 def test_coupon_reject_type(self): self.assertIsNone(b.parse_coupon(None))
 def test_refund_overuse(self):
  with self.assertRaises(ValueError): b.refund_amount(10,11)
 def test_delivery_bounds(self):
  self.assertEqual(b.delivery_window(30),30)
  with self.assertRaises(ValueError): b.delivery_window(31)
