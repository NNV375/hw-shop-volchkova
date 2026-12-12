from shop.coupons import PercentageCoupon
from shop.receipt import Receipt


def test_receipt_len(cart):
    receipt = Receipt(cart, PercentageCoupon(10))

    assert len(receipt) == 3


def test_receipt_full(cart):
    text = str(Receipt(cart, PercentageCoupon(10)))

    assert "Итого" in text
    assert "Скидка" in text
    assert "К оплате" in text
    for name in ("чай", "сыр", "кофе"):
        assert name in text


def test_receipt_no_coupon(cart):
    text = str(Receipt(cart))

    assert "Итого" in text
    assert "К оплате" not in text


def test_receipt_amounts(cart):
    text = str(Receipt(cart, PercentageCoupon(10)))

    assert "859.75" in text
    assert "773.77" in text
