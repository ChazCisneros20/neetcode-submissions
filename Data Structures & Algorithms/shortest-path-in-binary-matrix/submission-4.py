class Solution:
    #NOTES:
    # we count start cell as 1 length
    # up/down/left/right + up-right/down-left/up-left/down-right
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        if grid[0][0]==1 or grid[ROWS-1][COLS-1]==1:
            return -1 
        visited = set()
        row_dirs,col_dirs = [-1,1,0,0,-1,1,-1,1], [0,0,-1,1,1,-1,-1,1]
        row_queue, col_queue = collections.deque(), collections.deque()
        
        row_queue.append(0)
        col_queue.append(0)
        length=1
        while len(row_queue)>0:
            for i in range(len(row_queue)):
                r,c = row_queue.popleft(), col_queue.popleft()
                if r==ROWS-1 and c==COLS-1:
                    return length 
                for i in range(8):
                    dr,dc = row_dirs[i], col_dirs[i]
                    rr, cc = r+dr, c+dc
                    if (rr<0 or cc<0 or rr==ROWS or cc==COLS) or ((rr,cc) in visited) or (grid[rr][cc]==1):
                        continue 
                    #else:
                    row_queue.append(rr)
                    col_queue.append(cc)
                    visited.add((rr,cc))
            length+=1
        return -1
    