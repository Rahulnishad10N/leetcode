class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        n=len(questions)
        dp=[0 for _ in range(n)]

        for i in range(n-1,-1,-1):
            notpick=0
            if i+1<n:
                notpick=dp[i+1]
            pick=questions[i][0]
            if i+questions[i][1]+1<n:
                pick=questions[i][0]+dp[i+questions[i][1]+1]  

            dp[i]= max(notpick,pick)      

        return dp[0]      

