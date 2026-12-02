# class Solution:
#     def numSquares(self, n: int) -> int:
#         dp=[-1 for _ in range(n+1)]

#         def solve(n):

#             if n==0:
#                 return 0

#             if dp[n]!=-1:
#                 return dp[n]    

#             i=1
#             ans=float('inf')
#             while i*i<=n:
#                 ans=min(ans,1+solve(n-i*i))
#                 i+=1
            
#             dp[n]=ans
#             return dp[n]

#         return solve(n)                 


class Solution:
    def numSquares(self, n: int) -> int:
        dp=[0 for _ in range(n+1)]
        dp[0]=0

        for num in range(1,n+1):
            i=1
            ans=float('inf')
            while i*i<=num:
                ans=min(ans,1+dp[num-i*i])
                i+=1
            dp[num]=ans

        return dp[n]        
                

                