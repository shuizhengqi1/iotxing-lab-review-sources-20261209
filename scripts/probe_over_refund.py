"""Probe: can a partial refund exceed what the customer paid?"""
from shop.refund import refund_order

order = {"id": 7, "status": "paid", "paid_cents": 5000}
for amount in (2000, 8000, -100, 0):
    try:
        out = refund_order(order, amount)
        print(f"amount_cents={amount}: ACCEPTED refund_cents={out['refund_cents']} (paid 5000)")
    except Exception as e:
        print(f"amount_cents={amount}: REJECTED {type(e).__name__}: {e}")
