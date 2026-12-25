from collections import defaultdict
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = [[] for _ in range(len(nums)+1)]

        hashmap = defaultdict(int)

        for num in nums:
            hashmap[num]+=1
        
        for key, value in hashmap.items():
            freq[value].append(key)

        result = []

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                result.append(num)
                if len(result)==k:
                    return result
