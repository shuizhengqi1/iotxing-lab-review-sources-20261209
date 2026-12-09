"""Refunds for the shop. Fixture for the iotxing lab, not a real merchant."""

REFUNDABLE = {"paid"}


def refund_order(order, amount_cents=None):
    # status: paid / shipped / delivered / refunded
    if order["status"] not in REFUNDABLE:
        raise ValueError(f"cannot refund order in status {order['status']}")
    if amount_cents is None:
        amount_cents = order["paid_cents"]
    return {"order_id": order["id"], "refund_cents": amount_cents}
