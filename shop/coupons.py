from shop.cart import Cart


class PercentageCoupon:
    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("Процент должен быть в диапазоне 0–100")
        self.percent = percent

    def __call__(self, cart: Cart) -> float:
        return round(cart.total * (1 - self.percent / 100), 2)

    def __eq__(self, other):
        if not isinstance(other, PercentageCoupon):
            return NotImplemented
        return self.percent == other.percent

    def __repr__(self):
        return f"PercentageCoupon({self.percent}%)"



class FixedCoupon:
    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError(f"Сумма купона не может быть отрицательной: {amount}")
        self.amount = amount

    def __call__(self, cart: Cart) -> float:
        return round(max(0, cart.total - self.amount), 2)

    def __eq__(self, other):
        if not isinstance(other, FixedCoupon):
            return NotImplemented
        return self.amount == other.amount

    def __repr__(self):
        return f"FixedCoupon({self.amount}₽)"

