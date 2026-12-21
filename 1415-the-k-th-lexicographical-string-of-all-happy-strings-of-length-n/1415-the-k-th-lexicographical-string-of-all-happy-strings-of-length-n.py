
class Solution:
    def getHappyString(self, n: int, k: int) -> str:

        res = ""
        path = []
        count = 1

        def solve(pos, prev):
            nonlocal res, count

            if pos == n:
                if count == k:
                    res = "".join(path)
                    return

                count += 1
                return

            for i in "abc":
                char = i

                if char != prev:
                    path.append(char)
                    solve(pos + 1, char)
                    path.pop()
                    if res:
                        return 

        solve(0, "")
        return res
