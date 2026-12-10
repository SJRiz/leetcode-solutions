class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # looks like a hashmap problem, all arrays have DISTINCT integers
        # first we turn nums into a hm (storing nums and index), then update it according to operations
        
        nums_hm = {}
        res = [0] * len(nums)

        for i in range(len(nums)):
            nums_hm[nums[i]] = i
        
        for old, new in operations:
            prev_idx = nums_hm[old]
            del nums_hm[old]
            nums_hm[new] = prev_idx
        
        for new in nums_hm:
            res[nums_hm[new]] = new
        
        return res
