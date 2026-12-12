class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # you can replace any, but only one, element in the array with any number.
        # you then have to find a product of 3 numbers that give you the HIGHEST possible answer (not negative)
        # essentially you always want to replace a number with either 10^5 or -10^5.
        # so this is just a case by case problem, where we focus on the 2 absolute largest.

        # case 1: the highest and second highest both have the same sign; multiply by 10^5
        # case 2: the highest and second highest both have different signs; multiply by -10^5

        first, second = 0, 0
        for num in nums:
            if abs(num) > abs(second):
                if abs(num) > abs(first):
                    second = first
                    first = num
                else:
                    second = num
        
        if first * second >= 0:
            return first * second * 10**5
        else:
            return first * second * 10**5 * -1

        # what a stupid problem lol