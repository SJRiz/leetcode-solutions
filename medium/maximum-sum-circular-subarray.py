class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # one kadane's doesn't work. you would have to run kadane's algo n times.
        # but in that case, theres no point in doing kadanes, because you could just sum up to n from every index and get the exact same O(n^2)

        # another key insight, the max subarray can takes 2 forms; a full contigious one, or a fragmented one on each end, so we could calculate both and find the max.
        # the contigious one is easy, just kadanes.
        # the fragmented one could probably be done with prefix and suffix sums.
        # ^scratch that. actually, why dont we just find the smallest (negative) portion of the array and just slice it off from the sum?

        res = 0
        sweep = 0
        cut = 0
        smallest = float("inf")
        largest = float("-inf")

        for n in nums:
            # calculate the largest contigious array (the sweep)
            sweep = max(n, sweep + n)
            largest = max(largest, sweep)

            # calculate the largest contigious cut
            res += n
            cut = min(n, cut + n)
            smallest = min(smallest, cut)

        # prevent accidentally cutting the whole array
        if res == smallest:
            return largest

        return max(res - smallest, largest)