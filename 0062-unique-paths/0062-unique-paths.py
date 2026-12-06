class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        dp = [1 for _ in range(n)]

        for i in range(m-2, -1, -1):
            for j in range(n-1, -1, -1):
                right = 0
                if j+1 < n:
                    right = dp[j+1]

                down = dp[j]

                dp[j] = right + down


        return dp[0]