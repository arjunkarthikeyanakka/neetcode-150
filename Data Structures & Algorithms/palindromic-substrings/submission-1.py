class Solution:
    def countSubstrings(self, s: str) -> int:
        '''
        intuition: every palindromic substring has exactly one center: a character (odd length)
        or a gap between two characters (even length), so 2n-1 centers total. From each center,
        expand outward while s[l] == s[r]. Each successful expansion step is a distinct
        palindromic substring (different l, r), so count +1 per step. No double counting,
        since each substring maps to a single center.
        time: O(n^2), space: O(n) recursion depth (O(1) with a loop)
        '''
        ans=0
        def helper(l,r):
            nonlocal ans
            if l<0 or r>=n:
                return
            if s[l]==s[r]:
                ans+=1
                helper(l-1,r+1)
            return 

        n=len(s)
        for i in range(n):
            helper(i,i)
            helper(i,i+1)
        return ans