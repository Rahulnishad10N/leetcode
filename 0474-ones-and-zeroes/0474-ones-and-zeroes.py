class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        r=len(strs)

        dp=[[0 for _ in range(n+1)] for _ in range(m+1)]
        
        for i in range(m+1):
            for j in range(n+1):
                dp[i][j]=0

        for i in range(r-1,-1,-1):
            zero = strs[i].count('0')
            one = strs[i].count('1')
            for x in range(m,-1,-1):
                for y in range(n,-1,-1):
                    # notpick
                    notpick=dp[x][y]

                    # pick
                    pick=0        
                    if one<=y and zero<=x:
                        pick=1+dp[x-zero][y-one]

                    dp[x][y]= max(notpick,pick)    


        return dp[m][n]                   
        