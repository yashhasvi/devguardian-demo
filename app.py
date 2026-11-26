def calculate_discounted_price(price, discount_percent):
    discount = price * discount_percent / 100
    final_price = price - discount
    return round(final_price, 2)


def calculate_total(price, quantity):
    return round(price * quantity, 2)
