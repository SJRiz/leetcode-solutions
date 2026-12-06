class Solution:
    def numSquares(self, n: int) -> int:
        # this has to be dp or im killing myself
        # note that this is possible for all n > 1, because 1 is a perfect square and can be summed up to anything
        # recursive relationship for the minimum perfect squares of n is min(n - (perfect squares < n))
        # we also build the perfect squares list up to n

        dp = [0] * (n+1)

        for i in range(1, n+1):
            cand = 1
            smallest = float("inf")
            while cand*cand <= i:
                smallest = min(smallest, dp[i-cand*cand]+1)
                cand += 1
            dp[i] = smallest
            
        return dp[-1]