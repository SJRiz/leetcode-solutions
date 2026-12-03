class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # that one voting algorithm but u hold 2 buckets, and keep removing 3 distinct pairs and see who survives
        cand1 = cand2 = None
        count1 = count2 = 0

        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1 = num
                count1 = 1
            elif count2 == 0:
                cand2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        res = []
        threshold = len(nums) // 3
        for cand in (cand1, cand2):
            if cand is not None and nums.count(cand) > threshold:
                res.append(cand)

        return res