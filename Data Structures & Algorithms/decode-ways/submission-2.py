from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        '''
        intuition: at each index i you can decode 1 digit (if it's not '0') or 2 digits (if
        they form 10..26). dfs(i) = number of ways to decode s[i:]. Reaching the end counts as
        1 way; a leading '0' counts as 0. The same suffix is reached through different
        groupings, so memoize dfs(i) with @cache (Fibonacci-style overlap). @cache dec is unbounded
        lru cache, it is a total replacement for manual memoization.
        time: O(n), space: O(n)
        '''
        if s[0]=='0':
            return 0
        n=len(s)
        @cache
        def dfs(i):
            if i>=n or s[i]=='0':
                if i==n:
                    return 1
                return 0
            ans=0
            if i+1<n and int(s[i]+s[i+1])<=26:
                x=dfs(i+2)
                if x:
                    ans+=x
            x=dfs(i+1)
            if x:
                ans+=x
            return ans
        return dfs(0)