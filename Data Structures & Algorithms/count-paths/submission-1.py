class Solution:
    #m=rows, n=cols
    def uniquePaths(self, m: int, n: int) -> int:
        # iterative approach (BOTTOM-UP)
        prevRow = [0]*n
        for i in range(m):
            currRow = [0]*n
            currRow[n-1] = 1 # always make first value =1
            for c in range(n-2, -1, -1):
                #          = RIGHT + DOWN
                currRow[c] = currRow[c+1] + prevRow[c]
            prevRow = currRow 
        return prevRow[0]
                
        # matrix-dfs memoization approach(TOP-DOWN):
        # def memo(ROWS,COLS, r, c, cache):
        #     if r==ROWS or c==COLS:
        #         return 0 
        #     if (r,c) in cache:
        #         return cache[(r,c)]
        #     if r==ROWS-1 and c==COLS-1:
        #         return 1
        #     cache[(r,c)] = memo(ROWS,COLS,r+1,c,cache) + memo(ROWS,COLS,r,c+1,cache)
        #     return cache[(r,c)]
        # cache={}
        # return memo(m,n,0,0,cache)
