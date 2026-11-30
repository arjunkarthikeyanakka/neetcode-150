from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # time : O(nlogn) , space : O(n)
        # return [i for i,_ in Counter(nums).most_common(k)]
        
        # time : O(n) , space : O(n), bucket sort, no extra sorting needed, index-wise fetch does it.
        n=len(nums)
        bucket=[[] for _ in range(n+1)]
        d=Counter(nums)
        for key,val in d.items():
            bucket[val].append(key)
        ans=[]
        for i in range(n,-1,-1):
            for j in bucket[i]:
                ans.append(j)
                if len(ans)==k:
                    return ans