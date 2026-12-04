class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n=len(nums)
        dp={}

        def solve(i,target):
            if i==n:
                if target==0:
                    return 1
                return 0    
            if (i,target) in dp:
                return dp[(i,target)]
            pos=solve(i+1,target-nums[i])
            neg=solve(i+1,target+nums[i])

            dp[(i,target)]= neg+pos
            return dp[(i,target)]

        return solve(0,target)



      
        
        