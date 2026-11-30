class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
        time: O(n)
        space : O(n)
        you only start finding the seq from the lowest element of a sequence once, so dont worry about 
        dupe processing.
        '''
        n=len(nums)
        s=set(nums)
        ans=0
        for i in s:
            curr=0
            j=i
            if j-1 not in s:
                while j in s:
                    curr+=1
                    j+=1
            ans=max(ans,curr)
        return ans