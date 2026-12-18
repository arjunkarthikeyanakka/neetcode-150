class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        '''
        kadane's algo, fancy name for a simple sweeping problem.
        time : O(n), space : O(1)
        at every step, maximize the local variable with considering the new element or  
        just making its value the curr element.
        '''
        n=len(nums)
        curr=nums[0]
        ans=curr
        for i in range(1,n):
            curr=max(curr+nums[i],nums[i])
            ans=max(ans,curr)
        return ans