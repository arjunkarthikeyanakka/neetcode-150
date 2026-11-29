class Solution:
    def climbStairs(self, n: int) -> int:
        '''
        top down dp
        time : O(n)
        space : O(n)
        '''
        dp=[0]*(n+1)
        for i in range(min(3,n+1)):
            dp[i]=i
        for i in range(3,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]