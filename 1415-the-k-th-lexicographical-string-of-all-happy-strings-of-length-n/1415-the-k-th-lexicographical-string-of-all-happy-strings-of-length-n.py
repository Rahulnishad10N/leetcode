
class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        mp = {
            "0": "a",
            "1": "b",
            "2": "c"
        }

        res = ""
        path = []
        count = 1

        def solve(pos, prev):
            nonlocal res, count

            if res:
                return

            if pos == n:
                if count == k:
                    res = "".join(path)
                    return

                count += 1
                return

            for i in range(3):
                char = mp[str(i)]

                if char != prev:
                    path.append(char)
                    solve(pos + 1, char)
                    path.pop()

        solve(0, "")
        return res
