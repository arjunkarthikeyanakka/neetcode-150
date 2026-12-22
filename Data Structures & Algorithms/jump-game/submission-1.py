class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n=len(nums)
        dp=[False]*n
        dp[0]=True
        for i in range(n):
            for j in range(i):
                if not dp[i] and j+nums[j]>=i:
                    dp[i]|=dp[j]
        print(dp)
        return dp[-1]