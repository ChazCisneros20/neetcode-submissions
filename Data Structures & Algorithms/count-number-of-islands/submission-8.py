class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS=len(grid),len(grid[0])
        visited = set()
        row_dirs, col_dirs = [-1,1,0,0], [0,0,-1,1]
        def matrix_dfs(grid, r, c, visited):
            if (r<0 or c<0 or r==ROWS or c==COLS) or (grid[r][c]=='0') or ((r,c) in visited):
                return 
            visited.add((r,c))
            for i in range(4):
                dr,dc = row_dirs[i],col_dirs[i]
                matrix_dfs(grid, r+dr, c+dc, visited)
            # dont remove. we want to permanently mark visited cells as 'visited' 
            return 

        island_count=0
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]=='1' and (i,j) not in visited:
                    island_count+=1
                    matrix_dfs(grid, i, j, visited)
        return island_count