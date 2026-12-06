class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        path=[]
        res=[]
        

        def solve(i,target):
            if target<0 or len(path)>k:
                return
            if target==0 and len(path)==k:
                res.append(path.copy())
                return

            for j in range(i,10):
                path.append(j)
                solve(j+1,target-j)
                path.pop()

        solve(1,n)
        return res        




        