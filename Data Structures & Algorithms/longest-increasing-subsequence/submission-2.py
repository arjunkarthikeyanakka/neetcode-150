from functools import cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        '''
        dp state at i = the LIS ending at i. So, at every index, you will find 
        elements below its index and add 1 to their dp state, this is bottom up approach. 
        time : O(n^2) , space : O(n)
        '''
        n=len(nums)
        dp=[1]*n
        for i in range(n):
            for j in range(i):
                if nums[i]>nums[j]:
                    dp[i]=max(dp[i],1+dp[j])
        return max(dp)