class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:

        n=len(nums)
        path=[]
        res=[]
        st=set()

        def solve(i,prev):
            if len(path)>=2 and tuple(path) not in st:
                    res.append(path.copy())
                    st.add(tuple(path))
                    
            if i==n:
                return



            solve(i+1,prev)

            if nums[i]>=prev:
                path.append(nums[i])
                solve(i+1,nums[i])
                path.pop()

        solve(0,-101)

        return res        

        