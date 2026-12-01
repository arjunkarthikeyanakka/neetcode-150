class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        l=len(nums)
        n=l-1
        slow,fast=0,0
        while True:
            slow=nums[slow]
            fast=nums[nums[fast]]
            if slow==fast:
                break
        fast=0
        while True:
            slow=nums[slow]
            fast=nums[fast]
            if slow==fast:
                return slow