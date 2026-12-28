"""Catalog listing and pagination."""
from shop.config import PAGE_SIZE


def paginate(items, page, page_size=PAGE_SIZE):
    """Return the items on `page`. Pages are 1-indexed."""
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


def search(items, query):
    q = query.lower()
    return [i for i in items if q in i["name"].lower()]
