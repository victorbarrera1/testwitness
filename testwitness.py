"""TestWitness: curated business-logic mutation lab. Only bundled mutant IDs run."""
import os

MUTANT = os.environ.get('TW_MUTANT', '')

def _is(name): return MUTANT == name

def shipping_fee(subtotal):
    if subtotal < 50: return 6.0
    return 0.0

def discount(subtotal, code):
    if code == 'SAVE10': return round(subtotal * .10, 2)
    return 0.0

def quantity_allowed(quantity, stock):
    return isinstance(quantity, int) and 1 <= quantity <= stock

def tax(subtotal, rate):
    return round(subtotal * rate, 2)

def checkout_total(subtotal, discount_amount, shipping, tax_amount):
    return round(subtotal - discount_amount + shipping + tax_amount, 2)

def parse_coupon(code):
    if not isinstance(code, str): return None
    code = code.strip().upper()
    return code if code in {'SAVE10', 'FREESHIP'} else None

def refund_amount(paid, used):
    if used < 0 or used > paid: raise ValueError('used outside paid amount')
    return round(paid - used, 2)

def delivery_window(days):
    if days < 1 or days > 30: raise ValueError('days outside 1..30')
    return days

def eligible_for_free_shipping(subtotal):
    return subtotal >= 50

# Deliberate business mutations, keyed and documented in corpus/mutants.json.
if _is('M01'): # shipping threshold < to <=
    def shipping_fee(subtotal): return 6.0 if subtotal <= 50 else 0.0
if _is('M02'):
    def shipping_fee(subtotal): return 0.0 if subtotal < 50 else 6.0
if _is('M03'):
    def shipping_fee(subtotal): return 5.99 if subtotal < 50 else 0.0
if _is('M04'):
    def discount(subtotal, code): return round(subtotal * .10, 2) if code else 0.0
if _is('M05'):
    def discount(subtotal, code): return round(subtotal * .09, 2) if code == 'SAVE10' else 0.0
if _is('M06'):
    def discount(subtotal, code): return round(subtotal * .10, 1) if code == 'SAVE10' else 0.0
if _is('M07'):
    def quantity_allowed(quantity, stock): return isinstance(quantity, int) and 0 <= quantity <= stock
if _is('M08'):
    def quantity_allowed(quantity, stock): return isinstance(quantity, int) and 1 <= quantity < stock
if _is('M09'):
    def quantity_allowed(quantity, stock): return 1 <= quantity <= stock
if _is('M10'):
    def tax(subtotal, rate): return round(subtotal * rate, 1)
if _is('M11'):
    def tax(subtotal, rate): return round(subtotal + rate, 2)
if _is('M12'):
    def checkout_total(subtotal, discount_amount, shipping, tax_amount): return round(subtotal - discount_amount + shipping - tax_amount, 2)
if _is('M13'):
    def checkout_total(subtotal, discount_amount, shipping, tax_amount): return round(subtotal - discount_amount + shipping + tax_amount + 1, 2)
if _is('M14'):
    def parse_coupon(code): return code.upper() if isinstance(code, str) and code.upper() in {'SAVE10','FREESHIP'} else None
if _is('M15'):
    def parse_coupon(code):
        if not isinstance(code, str): return None
        code=code.strip().upper(); return code if code in {'SAVE10','FREESHIP','VIP'} else None
if _is('M16'):
    def refund_amount(paid, used):
        if used < 0 or used >= paid: raise ValueError('used outside paid amount')
        return round(paid-used,2)
if _is('M17'):
    def refund_amount(paid, used):
        if used < 0 or used > paid: raise ValueError('used outside paid amount')
        return round(paid-used,1)
if _is('M18'):
    def delivery_window(days):
        if days < 1 or days > 31: raise ValueError('days outside 1..31')
        return days
if _is('M19'):
    def delivery_window(days):
        if days < 0 or days > 30: raise ValueError('days outside 1..30')
        return days
if _is('M20'):
    def eligible_for_free_shipping(subtotal): return subtotal > 50
if _is('M21'):
    def eligible_for_free_shipping(subtotal): return subtotal >= 49.99
if _is('M22'):
    def parse_coupon(code):
        if not isinstance(code,str): return None
        code=code.strip(); return code if code in {'SAVE10','FREESHIP'} else None
if _is('M23'):
    def refund_amount(paid, used):
        if used < 0 or used > paid: raise ValueError('used outside paid amount')
        return paid-used
if _is('M24'):
    def quantity_allowed(quantity, stock): return isinstance(quantity,int) and 1 <= quantity <= stock + 1
