class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        if target==0:
                return 1
        
        dp=[0 for _ in range(target+1)]
        dp[0]=1

        for tar in range(1,target+1):
            ans=0
            for i in range(len(nums)):
                if nums[i]<=tar:
                    ans+=dp[tar-nums[i]]

            dp[tar]=ans        

        return dp[target]              
        