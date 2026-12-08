class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        ROWS,COLS=len(image),len(image[0])
        starting_color = image[sr][sc]
        if starting_color==color:
            return image 
        row_dirs=[-1,1,0,0]
        col_dirs=[0,0,-1,1]
        def matrix_dfs(image, r, c):
            if (r<0 or c<0 or r==ROWS or c==COLS) or (image[r][c]!=starting_color):
                return  
            image[r][c]=color
            for i in range(4):
                dr = row_dirs[i]
                dc = col_dirs[i]
                matrix_dfs(image, r+dr, c+dc)
            return 
        matrix_dfs(image, sr, sc)
        return image   
            
        

