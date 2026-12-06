class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        

        def solve(i):
            if len(path)==k:
                res.append(path.copy())
                return

            for j in range(i,n+1):
                path.append(j)
                solve(j+1)
                path.pop()

        path=[]
        res=[]
        solve(1)
        return res        


        