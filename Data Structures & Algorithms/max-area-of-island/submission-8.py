class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        row_dirs,col_dirs = [-1,1,0,0], [0,0,-1,1]

        def matrix_dfs(grid, r, c):
            if (r<0 or c<0 or r==ROWS or c==COLS) or (grid[r][c]==0):
                return 0 
            grid[r][c]=0 # mark visited spots by making them 0 (water) rather than a visited set()
            area = 1 
            for i in range(4):
                dr,dc = row_dirs[i], col_dirs[i]
                area += matrix_dfs(grid, r+dr, c+dc)
            return area 

        max_area = 0 # "If no island exists, return `0`"
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]==1:
                    curr_area = matrix_dfs(grid, i, j)
                    if curr_area > max_area:
                        max_area=curr_area
        return max_area 