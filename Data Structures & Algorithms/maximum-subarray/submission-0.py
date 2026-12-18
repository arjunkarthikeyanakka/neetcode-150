class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n=len(nums)
        curr=nums[0]
        ans=curr
        for i in range(1,n):
            curr=max(curr+nums[i],nums[i])
            ans=max(ans,curr)
        return ans