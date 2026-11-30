from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=Counter(nums)
        d=dict(sorted(d.items(),key=lambda x:-x[1]))
        return list(d.keys())[:k]