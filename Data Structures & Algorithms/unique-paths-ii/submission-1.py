class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        if obstacleGrid[ROWS-1][COLS-1]==1 or obstacleGrid[0][0]==1:
            return 0 
        def memo(grid, r, c, ROWS, COLS, cache):
            if r==ROWS or c==COLS or grid[r][c]==1:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]
            if r==ROWS-1 and c==COLS-1:
                return 1
            cache[(r,c)]=memo(grid,r+1,c,ROWS,COLS,cache)+memo(grid,r,c+1,ROWS,COLS,cache)
            return cache[(r,c)]
        return memo(obstacleGrid, 0, 0, ROWS, COLS, {})
        # matrix - dfs memoization top down approach
        