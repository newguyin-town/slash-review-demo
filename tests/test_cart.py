from shop.cart import CartTotal, shipping_cost


def test_cart_total():
    assert CartTotal([{"price": 10, "qty": 2}, {"price": 5, "qty": 1}]) == 25


def test_shipping_charged_on_small_order():
    assert shipping_cost(10) == 4.99
