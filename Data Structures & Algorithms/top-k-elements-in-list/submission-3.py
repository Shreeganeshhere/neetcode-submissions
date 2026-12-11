from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        count = [[] for _ in range(len(nums)+1)] 
        for keys, values in freq.items():
            count[values].append(keys)

        result = []
        for i in range(len(count) - 1, 0, -1):
            for j in count[i]:
                result.append(j)
                if len(result) == k:
                    return result
                   
