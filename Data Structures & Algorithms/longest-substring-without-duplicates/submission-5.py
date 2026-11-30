class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        maintain a last_seen arr, move the [l,r+1] window accordingly, if the current 
        char's last seen in the current range then move l to last_seen[char]+1
        time : O(n)
        space : O(1)
        '''
        n=len(s)
        last_seen=[None]*128
        l,r=0,0
        ans=0
        while r<n and l<=r:
            val=last_seen[ord(s[r])]
            if val is not None:
                if val>=l:
                    l=val+1
            last_seen[ord(s[r])]=r
            ans=max(ans,r-l+1)
            r+=1
        return ans