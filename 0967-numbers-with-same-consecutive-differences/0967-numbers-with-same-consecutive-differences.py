class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> list[int]:
        ans = []

        def solve(pos, path):
            if pos == n + 1:
                ans.append(path)
                return

            prev = path % 10

            for i in range(10):
                if pos == 1 and i != 0:
                    solve(pos + 1, path * 10 + i)

                elif pos > 1 and abs(prev - i) == k:
                    solve(pos + 1, path * 10 + i)

        solve(1, 0)
        return ans
