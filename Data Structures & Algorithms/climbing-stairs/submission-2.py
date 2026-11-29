class Solution:
    def climbStairs(self, n: int) -> int:
        '''
        the answer follows fib seq, fib[n]=fib[n-1]+fib[n-2]
        time : O(n), space : O(1)
        '''
        a,b=1,2
        if n==1:
            return a
        if n==2:
            return b
        c=a+b
        for i in range(3,n+1):
            c=a+b
            a=b
            b=c
        return c