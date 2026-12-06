class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        nums.sort()
        path=[]
        res=[]

        def solve(i):
            if i==n:
                res.append(path.copy())
                return
            
            j=i+1
            while j<n and nums[j]==nums[i]:
                j+=1

            solve(j)

            path.append(nums[i])    

            solve(i+1) 

            path.pop()


        solve(0)
        return res            

        