class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)

        def solve(i):
            if i==n:
                result.append(path.copy())
                return

            nottake=solve(i+1)
            path.append(nums[i])
            take=solve(i+1)
            path.pop()

        path=[]
        result=[]

        solve(0)
        return result      

           

        