from collections import deque
from typing import List

class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        n = len(grid)
        seen = set()
        q = deque()
        dirs = [[1,0], [0,1], [-1,0], [0,-1]]
        
        # set up multisource BFS
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    q.append((r, c))
                    seen.add((r, c))

        dist = 0
        while q:
            for _ in range(len(q)):
                x, y = q.popleft()
                grid[x][y] = dist
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and (nx, ny) not in seen:
                        seen.add((nx, ny))
                        q.append((nx, ny))
            dist += 1

        # Helper BFS to check if a path exists with safeness >= threshold
        def can_reach(threshold):
            if grid[0][0] < threshold or grid[n-1][n-1] < threshold:
                return False
            visited = {(0, 0)}
            path_q = deque([(0, 0)])
            
            while path_q:
                x, y = path_q.popleft()
                if x == n - 1 and y == n - 1:
                    return True
                for dx, dy in dirs:
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < n and 0 <= ny < n and 
                        (nx, ny) not in visited and grid[nx][ny] >= threshold):
                        visited.add((nx, ny))
                        path_q.append((nx, ny))
            return False
            
        # binary search for the MAXIMUM valid threshold
        lo, hi = 0, min(grid[0][0], grid[n-1][n-1])
        res = 0
        while lo <= hi:
            m = (lo + hi) // 2
            if can_reach(m):
                res = m       # m works, record it and try to go higher
                lo = m + 1
            else:
                hi = m - 1    # m is too strict, lower the threshold
        
        return res