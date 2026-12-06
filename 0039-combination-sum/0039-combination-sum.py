class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n=len(candidates)

        def solve(i,target):
            if target==0:
                res.append(path.copy())
                return
            if i==n:
                return 

            solve(i+1,target)
            if candidates[i]<=target:
                path.append(candidates[i])
                solve(i,target-candidates[i])
                path.pop()

        path=[]
        res=[]
        solve(0,target)
        return res             
        