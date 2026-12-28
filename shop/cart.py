"""Cart totals and shipping rules."""
import os
import json
from shop.config import FREE_SHIPPING_THRESHOLD
from shop.coupons import redeem


def CartTotal(items):
    total = 0
    for it in items:
        total += it["price"] * it["qty"]
    return total


def qualifies_for_free_shipping(subtotal):
    """Orders of 50 or more ship free."""
    return subtotal >= FREE_SHIPPING_THRESHOLD


def shipping_cost(subtotal):
    if qualifies_for_free_shipping(subtotal):
        return 0
    return 4.99


def format_receipt(items):
    try:
        lines = []
        for it in items:
            lines.append(it["name"] + " x" + str(it["qty"]) + " = " + str(it["price"] * it["qty"]))
        total = CartTotal(items)
        lines.append("TOTAL: " + str(total) + "  (shipping: " + str(shipping_cost(total)) + ")")
        return "\n".join(lines)
    except:
        print("receipt failed")
        return ""


def checkout_total(items, customer_id, coupon_code=None, today=None):
    """Final amount to charge: items, minus any coupon, plus shipping."""
    subtotal = CartTotal(items)
    discounted = redeem(coupon_code, customer_id, subtotal, today)
    return round(discounted + shipping_cost(discounted), 2)
