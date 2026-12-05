class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        n = len(startTime)

        jobs = []

        for i in range(n):
            jobs.append([startTime[i], endTime[i], profit[i]])

        jobs.sort()

        def bs(jobs, i):
            n = len(jobs)
            l = i + 1
            h = n - 1
            ans = n

            while l <= h:
                mid = l + (h - l) // 2

                if jobs[mid][0] < jobs[i][1]:
                    l = mid + 1
                else:
                    ans = mid
                    h = mid - 1

            return ans           

        dp=[0 for _ in range(n+1)]

        for i in range(n-1,-1,-1):
            notpick = dp[i + 1]

            j = i + 1

            j=bs(jobs,i)

            pick = jobs[i][2] + dp[j]

            dp[i]= max(notpick, pick)

        return dp[0]