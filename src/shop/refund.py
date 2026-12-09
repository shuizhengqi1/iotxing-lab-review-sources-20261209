"""Refunds for the shop. Fixture for the iotxing lab, not a real merchant."""

from shop import audit

REFUNDABLE = {"paid"}


def refund_order(order):
    # status: paid / shipped / delivered / refunded
    if order["status"] not in REFUNDABLE:
        raise ValueError(f"cannot refund order in status {order['status']}")
    audit.record("refund", order["id"])
    return {"order_id": order["id"], "refund_cents": order["paid_cents"]}
