from functools import lru_cache
class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0]=='0':
            return 0
        n=len(s)
        @lru_cache()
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