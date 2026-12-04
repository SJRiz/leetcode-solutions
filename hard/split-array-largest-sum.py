class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        res = r

        while l <= r:
            m = (l + r) // 2

            # greedily create subarrays
            curr = 0
            count = 1
            for num in nums:
                if curr + num > m:
                    curr = num
                    count += 1
                else:
                    curr += num
            
            # binary search
            if count <= k:
                r = m - 1
                res = min(res, m)
            else:
                l = m + 1
        
        return res
