class Solution:
    def maxArea(self, nums: List[int]) -> int:
        '''
        2 pointer, time = O(n), space : O(1)
        '''
        n=len(nums)
        ans=0
        l,h=0,n-1
        while l<h:
            ans=max(ans,min(nums[l],nums[h])*(h-l))
            if nums[l]<=nums[h]:
                l+=1
            else:
                h-=1
        return ans