class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            ans=float('inf')
            for coin in coins:
                if coin <= a:
                    ans=min(ans,1+dp[a-coin])
            dp[a]=ans        

        return -1 if dp[amount] == float('inf') else dp[amount]