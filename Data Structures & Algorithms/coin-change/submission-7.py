class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        '''
        intuition: dp[a] = min coins to make amount a. The last coin used is some c, so
        dp[a] = 1 + min(dp[a-c]) over coins c <= a. dp[0] = 0; unreachable stays inf.
        Smaller amounts are solved first, so every lookup is already computed (and reused).
        Answer is dp[amount], or -1 if inf.
        time: O(amount * coins), space: O(amount)
        '''
        if amount==0:
            return 0
        n=len(coins)
        if n==1:
            return amount//coins[0] if amount%coins[0]==0 else -1
        dp=[1e9]*(amount+1)
        dp[0]=0
        for i in range(amount+1):
            for j in coins:
                if j<=i:
                    dp[i]=min(dp[i],1+dp[i-j])
        return dp[-1] if dp[-1]!=1e9 else -1