class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])

        dp=[0 for _ in range(n)]
        dp[n-1]=grid[m-1][n-1]

        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):
                if i==m-1 and j==n-1:
                    continue
                right=float('inf')
                if j+1<n:
                    right=grid[i][j]+dp[j+1]

                down=float("inf")

                if i+1<m:
                    down=grid[i][j]+dp[j]

                dp[j]= min(right,down)    


        return dp[0]                
        