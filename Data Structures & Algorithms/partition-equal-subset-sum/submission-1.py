from functools import cache
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        @cache
        def helper(idx,curr=0):
            if idx>=n or curr==s//2:
                return curr==s//2
            return helper(idx+1,curr+nums[idx]) or helper(idx+1,curr)
        n=len(nums)
        ans=False
        s=sum(nums)
        if s&1:
            return False
        return helper(0)