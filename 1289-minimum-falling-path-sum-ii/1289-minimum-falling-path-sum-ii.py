class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [0] * (n+1)

        for i in range(m-1, -1, -1):
            dp1 = [0] * (n+1)
            for prev in range(-1, n):
                ans = float("inf")

                for j in range(n):
                    if j != prev:
                        ans = min(ans, grid[i][j] + dp[j+1])

                dp1[prev+1] = ans
            dp=dp1    

        return dp1[0]