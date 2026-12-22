class Solution:
    def jump(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[0]*n
        for i in range(n):
            for j in range(i):
                if not dp[i] and j+nums[j]>=i:
                    dp[i]=1+dp[j]
        # print(dp)
        return dp[-1]