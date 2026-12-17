
class Solution:
    def tallestBillboard(self, rods: list[int]) -> int:
        n = len(rods)
        s = sum(rods)

        dp = [[float("-inf")] * (2*s+1) for _ in range(n+1)]
        offset = s
        dp[n][offset] = 0

        for i in range(n-1, -1, -1):
            for diff in range(s, -s-1, -1):

                nottake = dp[i+1][diff+offset]

                choice1 = float("-inf")
                if diff + rods[i] <= s:
                    choice1 = dp[i+1][diff+offset+rods[i]]

                choice2 = float("-inf")
                if diff - rods[i] >= -s:
                    choice2 = rods[i] + dp[i+1][diff+offset-rods[i]]

                dp[i][diff+offset] = max(
                    nottake, choice1, choice2
                )

        return dp[0][offset]
