from functools import cache
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        '''
        this is top-down and 2d dp technically, because we have 2 states
        curr sum and curr index. can be converted to 1d dp bottom up - iterative.
        having a 2nd variable that is volatile like curr sum and ans or prod 
        that is corresponding to the curr index is mostly unnecessary and will
        not help when a @cache is added as it will not help cache properly
        because it will not help/prune in the future states, so we should check 
        all times, but here it helps us prune something early on if we are crossing
        a limit. Time : O(n*t), space : O(n*t)
        '''
        @cache
        def helper(idx,curr=0):
            if idx>=n or curr>=s//2:
                return curr==s//2
            return helper(idx+1,curr+nums[idx]) or helper(idx+1,curr)
        n=len(nums)
        ans=False
        s=sum(nums)
        if s&1:
            return False
        return helper(0)