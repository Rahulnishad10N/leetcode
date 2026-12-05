class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n = len(stones)
        total = sum(stones)
        target = total // 2

        dp = [False for _ in range(target + 1)]
        dp[0] = True

        for i in range(n - 1, -1, -1):
            for j in range(target, -1, -1):

                notpick = dp[j]
                pick = False

                if stones[i] <= j:
                    pick = dp[j - stones[i]]

                dp[j] = notpick or pick

        ans = float('inf')

        for i in range(len(dp)):
            if dp[i]:
                ans = min(ans, abs(i - (total - i)))

        return ans