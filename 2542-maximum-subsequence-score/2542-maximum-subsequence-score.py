class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        n=len(nums1)
        arr=[]
        heap=[]

        for i in range(n):
            arr.append([nums1[i],nums2[i]])

        arr.sort(key=lambda x: -x[1])
        total=0
        result=float('-inf')

        for i in range(k):
            total+=arr[i][0]
            heapq.heappush(heap,arr[i][0])

        result=max(result,total*arr[k-1][1])

        for i in range(k,n):
            total+=arr[i][0]
            heapq.heappush(heap,arr[i][0])
            total-=heapq.heappop(heap)
            result=max(result,total*arr[i][1])

        return result    


        