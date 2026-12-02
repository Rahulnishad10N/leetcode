class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        st = set(wordDict)
        n = len(s)

        l = max(map(len, st))
        size = l + 1

        dp = [False] * size
        dp[n % size] = True

        for i in range(n-1, -1, -1):
            ans = False

            for j in range(i, min(n, i+l)):
                a = s[i:j+1]

                if a in st:
                    ans = ans or dp[(j+1) % size]

                    if ans:
                        break

            dp[i % size] = ans

        return dp[0]