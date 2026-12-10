
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        path = []
        res = []

        def solve(t, open, close):
            if t == 0:
                res.append("".join(path))
                return

            if open < n:
                path.append("(")
                solve(t-1, open+1, close)
                path.pop()

            if close < open:
                path.append(")")
                solve(t-1, open, close+1)
                path.pop()

        solve(2*n, 0, 0)

        return res
