class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        '''
        intuition: dp[i] = can the prefix s[:i] be split into dictionary words. dp[0] = True
        (empty prefix). For each i, try every split point j: if s[:j] is splittable (dp[j])
        and the piece s[j:i] is in the word set, then s[:i] is splittable. Answer is dp[n].
        Using a set makes each word lookup O(1) average.
        time: O(n^2 * L) (n^2 split pairs, each slice + hash up to L), space: O(n)
        '''
        n=len(s)
        words=set(wordDict)
        dp=[False]*(n+1)
        dp[0]=True
        for i in range(1,n+1):
            for j in range(i):
                if dp[j] and s[j:i] in words:
                    dp[i]=True
                    break
        return dp[n]