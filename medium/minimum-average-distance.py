class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # lmao this is just prefix and suffix sums
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)

        pre_total = 0
        suf_total = 0
        for i in range(len(nums)):
            pre_total += nums[i]
            suf_total += nums[-(i+1)]
            prefix[i] = pre_total
            suffix[i] = suf_total

        # now run it
        smallest, idx = float("inf"), 0
        for i in range(len(nums)):
            left_div = i+1
            right_div = len(nums)-left_div
            left_average = prefix[i]//left_div
            right_average = 0 if right_div == 0 else suffix[len(nums)-i-2]//right_div
            average_diff = abs(left_average - right_average)

            if average_diff < smallest:
                idx = i
                smallest = average_diff
        # you can also solve with O(1) space, since u only ever use prefix[i] and its complement (prefix[n-1] - prefix[i])
        # ^ honestly much easier to do, i got caught up with the -2 BS
        return idx
