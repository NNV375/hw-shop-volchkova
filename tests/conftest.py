import pytest
from shop.cart import Cart
from shop.products import Product

@pytest.fixture
def cart():
    basket = Cart()
    basket += Product("чай", 149.5, 2)
    basket += Product("сыр", 320.0, 1)
    basket += Product("кофе", 80.25, 3)
    return basket
