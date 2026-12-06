class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        n=len(digits)

        mp={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        path=[]
        res=[]
        if not digits:
            return res

        def solve(i):
            if i==n:
                res.append("".join(path))
                return

            choice=mp[digits[i]]

            for j in choice:
                path.append(j)
                solve(i+1)
                path.pop()


        solve(0)
        return res            
        