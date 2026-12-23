class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # matrix-dfs memoization approach:
        def memo(ROWS,COLS, r, c, cache):
            if r==ROWS or c==COLS:
                return 0 
            if (r,c) in cache:
                return cache[(r,c)]
            if r==ROWS-1 and c==COLS-1:
                return 1
            cache[(r,c)] = memo(ROWS,COLS,r+1,c,cache) + memo(ROWS,COLS,r,c+1,cache)
            return cache[(r,c)]
        cache={}
        return memo(m,n,0,0,cache)
