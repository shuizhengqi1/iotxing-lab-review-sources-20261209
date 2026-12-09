import pytest
from shop.refund import refund_order


def test_paid_order_refunds_full_amount():
    assert refund_order({"id": 1, "status": "paid", "paid_cents": 5000})["refund_cents"] == 5000


def test_shipped_order_is_rejected():
    with pytest.raises(ValueError):
        refund_order({"id": 2, "status": "shipped", "paid_cents": 5000})


def test_partial_refund_returns_requested_amount():
    assert refund_order({"id": 3, "status": "paid", "paid_cents": 5000}, 2000)["refund_cents"] == 2000
