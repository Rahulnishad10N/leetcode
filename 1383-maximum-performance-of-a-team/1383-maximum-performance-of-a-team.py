class Solution:
    def maxPerformance(self, n: int, speed: list[int], efficiency: list[int], k: int) -> int:
        arr = []
        heap = []
        MOD = 10**9 + 7

        for i in range(n):
            arr.append([speed[i], efficiency[i]])

        arr.sort(key=lambda x: -x[1])

        total = 0
        result = 0

        for i in range(n):
            total += arr[i][0]
            heapq.heappush(heap, arr[i][0])

            if len(heap) > k:
                total -= heapq.heappop(heap)

            result = max(result, total * arr[i][1])

        return result % MOD