class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        bits=[0]*14
        for bit in range(14):
            for i in nums:
                if (1<<bit)&i:
                    bits[bit]+=1
        for bit in range(14):
            for i in range(1,len(nums)):
                if (1<<bit)&i:
                    bits[bit]-=1
        ans=0
        for i in range(14):
            if bits[i]>0:
                ans+=(1<<i)
        return ans