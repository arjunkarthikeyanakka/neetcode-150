class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        '''
        time : O(n)
        space : O(n)
        '''
        n=len(cost)
        dp=[i for i in cost]+[0]
        for i in range(2,n+1):
            dp[i]+=min(dp[i-2],dp[i-1])
        return min(dp[n],dp[n-1])
