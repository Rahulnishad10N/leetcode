class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        max_heap=[0 for _ in range(len(piles))]
        total=0
        for i in range(len(piles)):
            total+=piles[i]
            max_heap[i]=-piles[i]

        heapq.heapify(max_heap)    


        while k>0:
            a=-heapq.heappop(max_heap)
            remove=a//2
            total-=remove
            if a%2:
                heapq.heappush(max_heap,-(remove+1))
            else:
                heapq.heappush(max_heap,-remove)

            k-=1

        return total        


        

        