from shop.catalog import paginate, search


def test_search_is_case_insensitive():
    items = [{"name": "Red Mug"}, {"name": "Blue Plate"}]
    assert search(items, "mug") == [{"name": "Red Mug"}]


def test_first_page_starts_at_first_item():
    assert paginate(list(range(25)), 1, page_size=10) == list(range(10))


def test_last_page_holds_the_remainder():
    assert paginate(list(range(25)), 3, page_size=10) == [20, 21, 22, 23, 24]
