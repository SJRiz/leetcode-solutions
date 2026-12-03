class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.customer_count = 0
        self.discount = discount
        self.prod_to_price = {}

        for i in range(len(products)):
            self.prod_to_price[products[i]] = prices[i]

    def _apply_discount(self, bill: float):
        return bill * ((100 - self.discount) / 100)

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        bill = 0.0
        for i in range(len(product)):
            bill += (self.prod_to_price[product[i]]*amount[i])
        if self.customer_count % self.n == 0:
            bill = self._apply_discount(bill)
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)