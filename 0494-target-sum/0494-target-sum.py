
class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        S = sum(nums)
        offset = S
        width = 2 * S + 1

        if abs(target) > S:
            return 0

        dp = [[-1 for _ in range(width)] for _ in range(n+1)]

        def solve(i, rem):

            if i == n:
                return 1 if rem == 0 else 0

            idx = rem + offset

            if idx < 0 or idx >= width:
                return 0

            if dp[i][idx] != -1:
                return dp[i][idx]

            pos = solve(i + 1, rem - nums[i])
            neg = solve(i + 1, rem + nums[i])

            dp[i][idx] = pos + neg

            return dp[i][idx]

        return solve(0, target)
