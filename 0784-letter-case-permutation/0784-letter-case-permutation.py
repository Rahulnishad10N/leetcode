class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        n = len(s)
        ans = []

        def solve(i, path):
            if i == n:
                ans.append(path)
                return


            solve(i + 1, path + s[i])

            if s[i].isalpha():
                solve(i + 1, path + s[i].swapcase())

        solve(0, "")
        return ans