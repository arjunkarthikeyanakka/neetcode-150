class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        '''
        time : O(n), space : O(n)
        slide window over s2 of length(s1) check if each time freq is same or not.
        '''
        def same(a,b):
            for i in range(26):
                if a[i]!=b[i]:
                    return False
            return True
        n,m=len(s1),len(s2)
        if n>m:
            return False
        c1=[0]*26
        c2=[0]*26
        for i in s1:
            c1[ord(i)-97]+=1
        for i in range(n):
            c2[ord(s2[i])-97]+=1
        if same(c1,c2):
            return True
        for j in range(n,m):
            c2[ord(s2[j-n])-97]-=1
            c2[ord(s2[j])-97]+=1
            if same(c1,c2):
                return True
        return same(c1,c2)