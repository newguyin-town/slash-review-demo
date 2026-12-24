"""Coupon validation."""
from datetime import date

COUPONS = {
    "WELCOME10": {"percent": 10, "expires": date(2027, 12, 31)},
    "SUMMER25": {"percent": 25, "expires": date(2026, 8, 31)},
}


def apply_coupon(code, subtotal, today=None):
    today = today or date.today()
    c = COUPONS.get(code)
    if c is None or today > c["expires"]:
        return subtotal
    return round(subtotal * (1 - c["percent"] / 100), 2)
