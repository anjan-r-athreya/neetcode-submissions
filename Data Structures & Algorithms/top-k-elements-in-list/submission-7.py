from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = defaultdict(int)
        n = len(nums)

        for i in range(n):
            frequencies[nums[i]] += 1
        
        sort = sorted(frequencies.items(), key=lambda x:x[1], reverse=True)
        
        return [sort[i][0] for i in range(k)]