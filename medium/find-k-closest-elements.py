# this is slightly suboptimal; you can just sort the array first then sliding window

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        # heap of size k, based on condition of |a - x|

        hq = [] # stores (dist, num, id)
        res = []
        idx = 0

        for num in arr:
            distance = abs(num - x)
            heapq.heappush(hq, (distance, num, idx))
            idx += 1
        
        for i in range(k):
            res.append(heapq.heappop(hq)[1])

        return sorted(res)