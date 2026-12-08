class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # you run 2 binary searches
        # one to check the minimum candiate, and one for max candidate
        # if one fails, return [-1, -1]
        if not nums:
            return [-1, -1]
            
        upper = 0
        lower = len(nums)-1

        # find upper
        l, r = 0, len(nums)-1
        while l <= r:
            m = (l + r)//2
            if nums[m] <= target:
                upper = max(upper, m)
                l = m+1
            else:
                r = m-1
        
        if nums[upper] != target:
            return [-1, -1]
        
        # find lower
        l, r = 0, len(nums)-1
        while l <= r:
            m = (l + r)//2
            if nums[m] >= target:
                lower = min(lower, m)
                r = m-1
            else:
                l = m+1
        
        return [lower, upper]