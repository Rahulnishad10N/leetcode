class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        heap=[]

        for i in gifts:
            heapq.heappush(heap,-i)

        while k:
            elem=-heapq.heappop(heap)
            new=math.floor(math.sqrt(elem))
            heapq.heappush(heap,-new)
            k-=1

        
        ans=0
        while heap:
            ans+=-heapq.heappop(heap)

        return ans    