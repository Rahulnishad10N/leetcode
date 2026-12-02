class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:

        dp=[0 for _ in range(31)]
        dp[len(days)%31]=0

        for i in range(len(days)-1,-1,-1):
            choice1=costs[0]+dp[(i+1)%31]

            j=i
            while j<len(days) and days[j]<days[i]+7:
                j+=1
            choice2=costs[1]+dp[j%31]

            j=i
            while j<len(days) and days[j]<days[i]+30:
                j+=1
            choice3=costs[2]+dp[j%31]  

            dp[i%31]= min(choice1,min(choice2,choice3))

        return dp[0%31]        
        