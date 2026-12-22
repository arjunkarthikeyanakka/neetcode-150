from functools import cache
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        '''
        intuition: split into two equal halves <=> some subset sums to total/2.
        If the total is odd, impossible. Otherwise this is a 0/1 knapsack:
        dp[j] = True if some subset of the numbers seen so far sums to exactly j.
        time: O(n * target), space: O(target), target = sum/2
        '''
        n=len(nums)
        s=sum(nums)
        if s&1:
            return False
        s//=2
        dp=[False]*(s+1)
        dp[0]=True
        for i in nums:
            for j in range(s,i-1,-1):
                dp[j]|=dp[j-i]
        return dp[-1]