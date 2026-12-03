class StockSpanner:
    # montonic stack
    # store how many stocks were behind it when popping

    def __init__(self):
        self.stack = [] 

    def next(self, price: int) -> int:
        count = 1
        while self.stack and price >= self.stack[-1][0]:
            _, days = self.stack.pop()
            count += days
        self.stack.append((price, count))
        return count



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)