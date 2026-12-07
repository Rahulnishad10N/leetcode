class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)

        dp=[float("inf") for _ in range(n)]

        for j in range(n):
            dp[j]=matrix[n-1][j]

        for i in range(n-2,-1,-1):
            rvalue=float("inf")    
            for j in range(n-1,-1,-1):
                diagleft=float("inf")
                if j-1>=0:
                    diagleft=matrix[i][j]+dp[j-1]

                down=matrix[i][j]+dp[j]

                diagright=float("inf")
                if j+1<n:
                    diagright=matrix[i][j]+rvalue

                rvalue=dp[j]    
                dp[j]= min(diagleft,down,diagright)         
     

        ans=float("inf")

        for j in range(n):
            ans=min(ans,dp[j])

        return ans