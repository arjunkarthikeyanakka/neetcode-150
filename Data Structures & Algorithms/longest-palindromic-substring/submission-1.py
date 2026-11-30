class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''
        intuition: every palindrome mirrors around a center. There are 2n-1 centers (n
        odd-length centers on characters, n-1 even-length centers between characters).
        From each center, expand outward while s[l] == s[r], recording the longest match.
        time: O(n^2), space: O(n) (recursion stack; O(1) with a loop)
        most optimal : Manacher : O(n), O(n) but too complex to bring it up in an interview.
        '''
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