from datetime import date

from shop.cart import checkout_total
from shop.coupons import apply_coupon, redeem

TODAY = date(2027, 1, 15)


def test_percent_coupon():
    assert apply_coupon("WELCOME10", 100, TODAY) == 90


def test_flat_coupon():
    assert apply_coupon("FLAT20", 100, TODAY) == 80


def test_expired_coupon_is_ignored():
    assert apply_coupon("SUMMER25", 100, TODAY) == 100


def test_unknown_coupon_is_ignored():
    assert apply_coupon("NOPE", 100, TODAY) == 100


def test_single_use_coupon_only_applies_once():
    assert redeem("FIRSTORDER", "cust-1", 100, TODAY) == 85
    assert redeem("FIRSTORDER", "cust-1", 100, TODAY) == 100


def test_checkout_total_applies_coupon_then_shipping():
    items = [{"price": 30, "qty": 1}]
    assert checkout_total(items, "cust-2", "FLAT20", TODAY) == 14.99
