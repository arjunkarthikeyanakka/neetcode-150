class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # time : O(n) , space : O(n)
        n=len(nums)
        prefix=[i for i in nums]
        suffix=[i for i in nums]
        for i in range(1,n):
            prefix[i]*=prefix[i-1]
        for i in range(n-2,-1,-1):
            suffix[i]*=suffix[i+1]
        ans=[suffix[1]]
        for i in range(1,n-1):
            ans.append(prefix[i-1]*suffix[i+1])
        ans.append(prefix[-2])
        return ans