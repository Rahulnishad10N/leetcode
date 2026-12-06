class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        nums.sort()

        def solve():
            if len(path)==n:
                res.append(path.copy())
                return 

            for j in range(0,n):
                if j>0 and nums[j]==nums[j-1] and  not used[j-1]:
                    continue
                if used[j]:
                    continue 
                path.append(nums[j])
                used[j]=True
                solve()
                path.pop()
                used[j]=False

        path=[]
        used=[False for _ in range(n)]
        res=[]
        solve()
        return res
        