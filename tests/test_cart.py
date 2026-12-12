from shop.cart import Cart
from shop.products import Product


def test_cart_starts_empty():
    basket = Cart()

    assert len(basket) == 0
    assert bool(basket) is False


def test_cart_iadd_and_len():
    basket = Cart()
    basket += Product("сыр", 320.0, 1)
    basket += Product("чай", 149.5, 2)

    assert len(basket) == 2


def test_cart_getitem(cart):
    assert cart[0].name == "чай"


def test_cart_contains(cart):
    assert "чай" in cart
    assert "хлеб" not in cart


def test_cart_bool_after_add():
    basket = Cart()
    basket += Product("чай", 149.5, 2)

    assert bool(basket) is True


def test_cart_iter_order(cart):
    names = [product.name for product in cart]

    assert names == ["чай", "сыр", "кофе"]


def test_cart_total(cart):
    assert cart.total == 859.75


class TestCartContains:
    def test_existing_product(self, cart):
        assert "чай" in cart

    def test_missing_product(self, cart):
        assert "хлеб" not in cart

    def test_name_is_case_sensitive(self, cart):
        assert "Чай" not in cart