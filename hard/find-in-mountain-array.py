# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        # this is an incredibly weird question, but it looks like a dual binary search
        # only issue is figuring out where the peak is
        # okay looks like its actually 3 binary searches lol

        # first find the peak, found when arr[i-1] < arr[i] > arr[i+1]
        # move left when arr[i] < arr[i+1], right when less
        l, r = 1, mountainArr.length()-2
        peak = l

        while l <= r:
            m = (l+r)//2
            curr = mountainArr.get(m)
            left, right = mountainArr.get(m-1), mountainArr.get(m+1)
            if (left < curr and curr > right):
                peak = m
                break
            elif left < curr < right:
                l = m+1
            else:
                r = m-1

        # check left of peak
        l, r = 0, peak
        while l <= r:
            m = (l+r)//2
            curr = mountainArr.get(m)
            if curr == target:
                return m
            elif curr < target:
                l = m+1
            else:
                r = m-1

        # check right of peak:
        l, r = peak, mountainArr.length()-1
        while l <= r:
            m = (l+r)//2
            curr = mountainArr.get(m)
            if curr == target:
                return m
            elif curr > target:
                l = m+1
            else:
                r = m-1
        
        return -1