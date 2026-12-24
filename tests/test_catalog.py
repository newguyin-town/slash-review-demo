from shop.catalog import search


def test_search_is_case_insensitive():
    items = [{"name": "Red Mug"}, {"name": "Blue Plate"}]
    assert search(items, "mug") == [{"name": "Red Mug"}]
