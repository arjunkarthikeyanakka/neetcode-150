class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        '''
        screams greedy but its not, you take current max and min into diff local var
        then you maximize curr_max, curr_min, i and minimize them with function var
        you will get your answer. time : O(n), space : O(1) aux
        '''
        n=len(nums)
        ans=nums[0]
        mx,mn=nums[0],nums[0]
        for i in nums[1:]:
            curr_max,curr_min=mx*i,mn*i
            mx=max(curr_max,i,curr_min)
            mn=min(curr_min,i,curr_max)
            ans=max(ans,mx)
        return ans