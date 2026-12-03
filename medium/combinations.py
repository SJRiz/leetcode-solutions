class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # make sure greater indexes have greater values

        res = []
        path = []

        def dfs(prev):
            if len(path) == k:
                res.append(path[:])
                return
            # lets say n = 7 and k = 3. the max combination value is [5, 6, 7]
            for i in range(prev, n-(k-len(path)-1)+1):
                path.append(i)
                dfs(i+1)
                path.pop()
        dfs(1)
        return res
            
