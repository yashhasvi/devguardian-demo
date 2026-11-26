from app import calculate_discounted_price, calculate_total


def test_discount_calculation():
    assert calculate_discounted_price(1000, 10) == 900


def test_total_calculation():
    assert calculate_total(500, 2) == 1000


def test_zero_discount():
    assert calculate_discounted_price(500, 0) == 500
