class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0]==1:
            return 0
        if grid[ROWS-1][COLS-1]==1:
            return 0 
        visited = set()
        #up/down/left/right 
        row_dirs = [-1, 1, 0, 0]
        col_dirs = [0, 0, -1, 1]

        def matrix_DFS(matrix, r, c, visited):
            if r<0 or c<0 or r==ROWS or c==COLS or (r,c) in visited or matrix[r][c]==1:
                return 0 
            if r==ROWS-1 and c==COLS-1:
                return 1 
            visited.add((r,c))
            count = 0 
            for i in range(4): # for the 4 dirs
                dr, dc = row_dirs[i], col_dirs[i]
                count += matrix_DFS(matrix, r+dr, c+dc, visited)
            visited.remove((r,c)) # remove this cell from visited. it may need to be revisited 
                                  # for a new path 
            return count             

        return matrix_DFS(grid, 0, 0, visited)