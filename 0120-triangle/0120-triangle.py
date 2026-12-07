class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)

        for i in range(n):
            triangle[n-1][i]=triangle[n-1][i]


        for i in range(n-2,-1,-1):
            for j in range(i,-1,-1):
                down=triangle[i][j]+triangle[i+1][j]   
                diag=triangle[i][j]+triangle[i+1][j+1]

                triangle[i][j]= min(down, diag)    



        return triangle[0][0]       
        