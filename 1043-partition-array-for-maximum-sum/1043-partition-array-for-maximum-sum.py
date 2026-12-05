class Solution:
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:
        n=len(arr)

        dp=[0 for _ in range(k)]
        size=k
        for i in range(n-1,-1,-1):
            maxi=0
            ans=0
            for j in range(i,min(n,k+i)):
                maxi=max(arr[j],maxi)
                l=j-i+1
                ans=max(ans,l*maxi+dp[(j+1)%size])

            dp[i%size]= ans




        return dp[0]       
        