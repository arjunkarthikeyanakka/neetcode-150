from functools import cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        '''
        bottom up approach, memo : @cache
        you call dfs(amount) and the rest will be calculated.
        time : O(n*t) space: O(t)
        '''
        @cache
        def dfs(x):
            if x==0:
                return 0
            mn=1e9
            for coin in coins:
                if coin<=x:
                    mn=min(mn,1+dfs(x-coin))
            return mn
        ans=dfs(amount) 
        return ans if ans!=1e9 else -1