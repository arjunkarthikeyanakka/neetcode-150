class Solution:
    def rob(self, nums: List[int]) -> int:
        '''
        maximize robbing current house and summed robberies until i-2 house, or dont rob current house and only keep until summed robberies until i-1 house.
        time : O(n)
        space : O(n)
        '''
        n=len(nums)
        dp=[i for i in nums]+[0]
        dp[1]=max(dp[0],dp[1])
        for i in range(2,n+1):
            dp[i]=max(dp[i]+dp[i-2],dp[i-1])
        # print(dp)
        return max(dp)