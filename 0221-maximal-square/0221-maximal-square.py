
class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:

        m = len(matrix)
        n = len(matrix[0])

        nxt = [0] * (n + 1)
        ans = 0

        for i in range(m-1, -1, -1):

            prev = [0] * (n + 1)

            for j in range(n-1, -1, -1):

                if matrix[i][j] == "1":

                    prev[j] = 1 + min(
                        nxt[j],
                        prev[j+1],
                        nxt[j+1]
                    )

                    ans = max(ans, prev[j])

            nxt = prev

        return ans * ans
