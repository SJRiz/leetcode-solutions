class Solution:
    def totalNQueens(self, n: int) -> int:
        # backtracking with pruning
        # each queen must be in there own row, col, and 2 diagonals
        # how to prevent duplicates? we can do a 1D index and ensure we dont ever go backwards
        # so if the board is 4 * 4, then we go from 0 - 15
        # or we can just strictly go downwards lol

        cols = set()
        poss = set()
        negs = set()
        cnt = 0

        def dfs(row):
            if row == n:
                nonlocal cnt
                cnt += 1
                return

            for col in range(n):
                if col in cols or col-row in poss or col+row in negs:
                    continue
                cols.add(col)
                poss.add(col-row)
                negs.add(col+row)
                dfs(row+1)
                cols.remove(col)
                poss.remove(col-row)
                negs.remove(col+row)
        dfs(0)
        return cnt