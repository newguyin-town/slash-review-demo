"""Refund calculation."""

RESTOCKING_FEE_PERCENT = 10


def refund_amount(price, qty, opened):
    """Opened items incur a restocking fee; unopened are refunded in full."""
    amount = price * qty
    if opened:
        amount -= amount * RESTOCKING_FEE_PERCENT / 100
    return round(amount, 2)


def is_refundable(days_since_purchase):
    return days_since_purchase <= 30
