class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Let f(x) = numbers of elements in the set a or b or c (which we can find with the inclusion exclusion)
        # perform binary search on the input x until f(x) = n

        def f(x):
            return (x//a + x//b + x//c - x//math.lcm(a, b) - x//math.lcm(b, c) - x//math.lcm(c, a) + x//math.lcm(a, b, c))

        l, r = 1, 2 * 10**9
        res = 0
        while l <= r:
            mid = (l + r)//2
            amount = f(mid)
            if amount >= n:
                res = mid
                r = mid-1
            else:
                l = mid+1
        
        return res
