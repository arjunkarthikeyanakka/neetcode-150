class Solution:
    def rob(self, arr: List[int]) -> int:
        def helper(nums):
            '''
            this is house robber 1
            '''
            n=len(nums)
            dp=[i for i in nums]+[0]
            dp[1]=max(dp[0],dp[1])
            for i in range(2,n+1):
                dp[i]=max(dp[i]+dp[i-2],dp[i-1])
            return max(dp)
        n=len(arr)
        if n<4:
            return max(arr)
        '''
        return max of array excluding first and last element and solve.
        time : O(n)
        space : O(n)
        '''
        return max(helper(arr[:-1]),helper(arr[1:]))