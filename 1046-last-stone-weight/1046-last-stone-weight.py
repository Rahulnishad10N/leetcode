class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heap=[]
        n=len(stones)

        for i in range(n):
            heap.append(-stones[i])

        heapq.heapify(heap)

        while len(heap)>1:
            a=-heapq.heappop(heap)    
            b=-heapq.heappop(heap)
            rem=abs(a-b)
            if rem:
                heapq.heappush(heap,-rem) 

        return -heap[0] if heap else 0           
        