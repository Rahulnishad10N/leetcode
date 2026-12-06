class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:

        m=len( obstacleGrid)
        n=len( obstacleGrid[0])
        if obstacleGrid[m-1][n-1] == 1:
            return 0

        dp=[0 for _ in range(n)]

        for i in range(n-1,-1,-1):
            if obstacleGrid[m-1][i]==0:
                dp[i]=1
            else:
                break

        for i in range(m-2,-1,-1):
            for j in range(n-1,-1,-1):

                right=0
                if j+1<n and  obstacleGrid[i][j]!=1:
                    right=dp[j+1]

                down=0
                if i+1<m and obstacleGrid[i][j]!=1:
                    down=dp[j]

                dp[j]= right+down    


        return dp[0]