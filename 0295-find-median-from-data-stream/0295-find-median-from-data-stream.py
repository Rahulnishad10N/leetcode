class MedianFinder:

    def __init__(self):
        self.left=[]
        self.right=[]
        

    def addNum(self, num: int) -> None:
        ## push into left
        heapq.heappush(self.left,-num)

        ## size balnce 
        if len(self.left)>len(self.right)+1:
            heapq.heappush(self.right,-heapq.heappop(self.left))


        ## maintain order

        if self.left and self.right and -self.left[0]>self.right[0]:
            a=-heapq.heappop(self.left)
            b=heapq.heappop(self.right)
            heapq.heappush(self.left,-b)
            heapq.heappush(self.right,a)

        

    def findMedian(self) -> float:
        if len(self.left)>len(self.right):
            return -self.left[0]

        a=-self.left[0]+self.right[0]
        return a/2    
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()