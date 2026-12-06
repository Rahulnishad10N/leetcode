class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])


        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                if i==m-1 and j==n-1:
                    continue
                right=float('inf')
                if j+1<n:
                    right=grid[i][j]+grid[i][j+1]

                down=float("inf")

                if i+1<m:
                    down=grid[i][j]+grid[i+1][j]

                grid[i][j]= min(right,down)    


        return grid[0][0]                
        