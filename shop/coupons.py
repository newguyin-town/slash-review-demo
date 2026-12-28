"""Coupon validation and redemption."""
from datetime import date

COUPONS = {
    "WELCOME10": {"percent": 10, "expires": date(2027, 12, 31)},
    "SUMMER25": {"percent": 25, "expires": date(2026, 8, 31)},
    "FLAT20": {"amount": 20, "expires": date(2027, 6, 30)},
    "FIRSTORDER": {"amount": 15, "expires": date(2027, 12, 31), "single_use": True},
}

_redeemed = set()


def apply_coupon(code, subtotal, today=None):
    today = today or date.today()
    c = COUPONS.get(code)
    if c is None or today > c["expires"]:
        return subtotal
    if "amount" in c:
        return round(max(0, subtotal - c["amount"]), 2)
    return round(subtotal * (1 - c["percent"] / 100), 2)


def redeem(code, customer_id, subtotal, today=None):
    """Apply a coupon for a customer at checkout, enforcing single-use coupons."""
    c = COUPONS.get(code)
    if c and c.get("single_use"):
        key = (code, customer_id)
        if key in _redeemed:
            return subtotal
        _redeemed.add(key)
    return apply_coupon(code, subtotal, today)
