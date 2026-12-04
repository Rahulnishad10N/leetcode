class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[0 ,0]
        dp[0]=0
        dp[1]=0

        for i in range(n-1,-1,-1):
            curr=[0,0]
            for prev in range(1,-1,-1):

                nottake=dp[prev]

                if prev==0:
                    take=-nums[i]+dp[1]
                else:
                    take=nums[i]+dp[0]

                curr[prev]= max(nottake,take)
            dp=curr    



        return dp[1]            

