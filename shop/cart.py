class Cart:
    def __init__(self):
        self._products = []

    def __iadd__(self, product):
        self._products.append(product)
        return self

    def __len__(self):
        return len(self._products)

    def __getitem__(self, i):
        return self._products[i]

    def __contains__(self, name):
        return any(p.name == name for p in self._products)

    def __bool__(self):
        return bool(self._products)

    def __iter__(self):
        yield from self._products

    @property
    def total(self):
        return sum(p.total for p in self._products)

