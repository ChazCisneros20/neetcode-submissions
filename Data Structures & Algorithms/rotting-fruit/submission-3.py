class Solution:
    #NOTES:
    # we can treat minutes similar to length
    # multiple rot cells will be initialized, we must 'double-for-loop' to source them
    # and queue them
    # instead of a visited() hashSet, marking new cells as 'rotted'(2) is our marker
    # DONT FORGET! source
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        row_dirs,col_dirs = [-1,1,0,0], [0,0,-1,1]
        row_queue,col_queue = collections.deque(), collections.deque() 
        fresh_fruits_count = 0
        # source the rotted fruits, keep track + count fresh fruits
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]==2:
                    row_queue.append(i)
                    col_queue.append(j)
                elif grid[i][j]==1:
                    fresh_fruits_count+=1

        # perform Matrix-BFS
        minute=0
        while len(row_queue)>0:
            for i in range(len(row_queue)):
                r,c = row_queue.popleft(), col_queue.popleft()
                for i in range(4):
                    dr,dc = row_dirs[i], col_dirs[i]
                    rr,cc = r+dr, c+dc
                    if (rr<0 or cc<0 or rr==ROWS or cc==COLS) or (grid[rr][cc]!=1):
                        continue
                    #else:
                    row_queue.append(rr)
                    col_queue.append(cc)
                    grid[rr][cc]=2 # instead of visited.add((rr,cc)) we mark as a rot [2]
                    fresh_fruits_count-=1 # each rot is 1 less fresh fruit
            if len(row_queue)>0: 
                minute+=1
        # if there are still fresh fruits remaining, the rot process failed, return -1
        # if there are NO fresh fruits remaining, the rot process succeeded, return the minutes it took
        if fresh_fruits_count == 0:
            return minute 
        else:
            return -1