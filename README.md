# slash-review-demo

A tiny shop backend (users, catalog, cart, refunds, coupons) used to try out automated PR review.

## Layout
- `shop/db.py` – sqlite user lookups
- `shop/config.py` – settings
- `shop/catalog.py` – listing and pagination
- `shop/cart.py` – cart totals, shipping and checkout total
- `shop/refunds.py` – refund calculation
- `shop/coupons.py` – percent and fixed-amount coupons, single-use redemption
- `tests/` – pytest suite

## Run tests
```
pip install pytest
pytest
```
