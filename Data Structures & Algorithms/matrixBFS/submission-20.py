class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS,COLS=len(grid), len(grid[0])
        if grid[0][0]==1 or grid[ROWS-1][COLS-1]==1:
            return -1 
        row_dirs,col_dirs = [-1,1,0,0], [0,0,-1,1]
        row_queue,col_queue = collections.deque(), collections.deque()
        visited=set()

        # b/c top-left (0,0) cell is valid, we can use it to start BFS algo.
        row_queue.append(0)
        col_queue.append(0)
        length=0
        while len(row_queue) > 0: # or col_queue
            for i in range(len(row_queue)):
                r,c = row_queue.popleft(), col_queue.popleft()
                if r==ROWS-1 and c==COLS-1: # it is found
                    return length
                for i in range(4):
                    dr,dc = row_dirs[i], col_dirs[i]
                    if (r+dr<0 or c+dc<0 or r+dr==ROWS or c+dc==COLS) or ((r+dr,c+dc) in visited) or (grid[r+dr][c+dc]==1):
                        continue 
                    #else:
                    row_queue.append(r+dr)
                    col_queue.append(c+dc)
                    visited.add((r+dr,c+dc))
            length+=1 
        return -1 

                    


