class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        n=len(candidates)
        candidates.sort()
        path=[]
        res=[]

        def solve(i,target):
            if i==n:
                if target==0:
                    res.append(path.copy())
                return
            
            j=i+1
            while j<n and candidates[j]==candidates[i]:
                j+=1

            solve(j,target)

            if candidates[i]<=target:
                path.append(candidates[i])    

                solve(i+1,target-candidates[i]) 

                path.pop()


        solve(0,target)
        return res
        