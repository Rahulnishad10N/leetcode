class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        heap=[]

        m=len(mat)
        n=len(mat[0])

        def bs(arr):
            l=0
            h=len(arr)-1
            ans=0
            
            while l<=h:
                mid=l+(h-l)//2

                if arr[mid]==1:
                    ans=mid+1
                    l=mid+1
                else:
                    h=mid-1

            return ans            

        for i in range(m):
            soldier=bs(mat[i])
            heapq.heappush(heap,(-soldier,-i))
            if len(heap)>k:
                heapq.heappop(heap)

        ans=[0 for _ in range(k)]
        j=k-1
        while heap:
            soldier,idx=heapq.heappop(heap)
            ans[j]=-idx
            j-=1
 

        return ans        
        