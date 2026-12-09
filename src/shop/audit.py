"""Audit log for refunds."""

EVENTS = []


def record(event, order_id):
    EVENTS.append({"event": event, "order_id": order_id})
