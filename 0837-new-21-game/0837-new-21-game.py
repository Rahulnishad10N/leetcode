class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        dp=[0 for _ in range(k+maxPts)]
        for i in range (k,k+maxPts):
            if i<=n:
                dp[i]=1
        window = min(maxPts, n-k+1)        

        for i in range(k-1,-1,-1):
            dp[i] = window / maxPts
            window+=dp[i]
            window-=dp[i+maxPts]
            

        return dp[0]       
        