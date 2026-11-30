class Cashier(object):
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product, amount):
        # Calculate the subtotal using constant-time price lookups.
        total = sum(self.prices[p] * qty for p, qty in zip(product, amount))
        self.count += 1

        # Apply the discount to every nth customer.
        if self.count % self.n == 0:
            return total * (100 - self.discount) / 100.0
        return float(total)
