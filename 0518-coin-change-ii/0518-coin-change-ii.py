class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n=len(coins)
        dp=[0 for _ in range(amount+1)]
        dp[0]=1
        for i in range(n-1,-1,-1):
            for amu in range(amount+1):  
                notpick=dp[amu]
                pick=0
                if coins[i]<=amu:
                    pick=dp[amu-coins[i]]

                dp[amu] = notpick+pick 


        return dp[amount]   

                       
        