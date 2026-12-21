import pytest

from shop.coupons import FixedCoupon, PercentageCoupon


def test_percent_discount(cart):
    assert PercentageCoupon(10)(cart) == 773.77


def test_percent_zero_ok(cart):
    assert PercentageCoupon(0)(cart) == 859.75


@pytest.mark.parametrize(
    "percent",
    [-5, 101, 150],
    ids=["negative-percent", "above-100", "150-percent"],
)
def test_percent_out_of_range(percent):
    with pytest.raises(ValueError, match="диапазоне"):
        PercentageCoupon(percent)


def test_percent_eq(cart):
    coupon = PercentageCoupon(10)

    assert coupon == PercentageCoupon(10)
    assert coupon != PercentageCoupon(20)
    assert coupon != cart


def test_percent_repr():
    assert repr(PercentageCoupon(10)) == "PercentageCoupon(10%)"


def test_fixed_discount(cart):
    assert FixedCoupon(50)(cart) == 809.75


def test_fixed_floor(cart):
    assert FixedCoupon(10_000)(cart) == 0.0


def test_fixed_validation():
    with pytest.raises(ValueError, match="отрицательной"):
        FixedCoupon(-50)


def test_fixed_repr():
    assert repr(FixedCoupon(50)) == "FixedCoupon(50₽)"


def test_fixed_eq():
    assert FixedCoupon(50) == FixedCoupon(50)
    assert FixedCoupon(50) != FixedCoupon(100)
