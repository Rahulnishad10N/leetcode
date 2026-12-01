class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        left = []
        right = []

        i = 0
        j = len(costs) - 1
        ans = 0

        a = candidates
        while a and i <= j:
            heapq.heappush(left, costs[i])
            i += 1
            a -= 1

        a = candidates
        while a and j >= i:
            heapq.heappush(right, costs[j])
            j -= 1
            a -= 1

        while k > 0:

            if left and right:
                if left[0] <= right[0]:
                    ans += heapq.heappop(left)

                    if i <= j:
                        heapq.heappush(left, costs[i])
                        i += 1
                else:
                    ans += heapq.heappop(right)

                    if i <= j:
                        heapq.heappush(right, costs[j])
                        j -= 1

            elif left:  # Only left has elements
                ans += heapq.heappop(left)

                if i <= j:
                    heapq.heappush(left, costs[i])
                    i += 1

            else:  # Only right has elements
                ans += heapq.heappop(right)

                if i <= j:
                    heapq.heappush(right, costs[j])
                    j -= 1

            k -= 1

        return ans
