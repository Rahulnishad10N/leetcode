
class Solution:
    def maximumTotalDamage(self, power: List[int]) -> int:

        def binarySearch(arr, target):
            n = len(arr)
            l = 0
            h = n - 1
            ans = n

            while l <= h:
                mid = l + (h - l) // 2

                if arr[mid] > target:
                    ans = mid
                    h = mid - 1
                else:
                    l = mid + 1

            return ans

        freq = {}

        for i in power:
            freq[i] = freq.get(i, 0) + i

        arr = sorted(freq.items())
        values = [x[0] for x in arr]

        n = len(arr)

        next1 = next2 = next3 = 0

        for i in range(n - 1, -1, -1):

            notpick = next1

            j = binarySearch(values, values[i] + 2)

            jump = j - i

            if jump == 1:
                pick = arr[i][1] + next1
            elif jump == 2:
                pick = arr[i][1] + next2
            else:
                pick = arr[i][1] + next3

            curr = max(pick, notpick)

            next1, next2, next3 = curr, next1, next2

        return next1
