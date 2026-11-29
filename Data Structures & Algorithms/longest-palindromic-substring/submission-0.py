class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans=''
        def helper(l,r,ispal=True):
            nonlocal ans
            if l<0 or r>=n:
                return ispal
            if s[l]==s[r]:
                if len(ans)<r-l+1:
                    ans=s[l:r+1]
                return helper(l-1,r+1,True)
            return False

        n=len(s)
        for i in range(n):
            helper(i,i)
            helper(i,i+1)
        return ans