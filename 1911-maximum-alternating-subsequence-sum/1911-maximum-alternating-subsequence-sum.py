class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[0 ,0]
        dp[0]=0
        dp[1]=0

        for i in range(n-1,-1,-1):
            for prev in range(1,-1,-1):

                nottake=dp[prev]

                if prev==0:
                    take=-nums[i]+dp[1]
                else:
                    take=nums[i]+dp[0]

                dp[prev]= max(nottake,take)    



        return dp[1]            

