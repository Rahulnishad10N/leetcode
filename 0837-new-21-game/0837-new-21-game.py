# class Solution:
#     def new21Game(self, n: int, k: int, maxPts: int) -> float:
#         dp=[0 for _ in range(k+maxPts)]
#         for i in range (k,k+maxPts):
#             if i<=n:
#                 dp[i]=1
#         window = min(maxPts, n-k+1)        

#         for i in range(k-1,-1,-1):
#             dp[i] = window / maxPts
#             window+=dp[i]
#             window-=dp[i+maxPts]
            

#         return dp[0] 

class Solution:
    def new21Game(self, n: int, k: int, maxPts: int) -> float:
        if k == 0 or n >= k + maxPts - 1:
            return 1.0
        dp=[0 for _ in range(maxPts+1)]
        size=maxPts+1
        window =0  
        for i in range (k,k+maxPts):
            if i<=n:
                dp[i%size]=1 
            window+=dp[i%size]         

        for i in range(k-1,-1,-1):
            dp[i%size] = window / maxPts
            window+=dp[i%size]
            window-=dp[(i+maxPts)%size]
            

        return dp[0] 

        