class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!=len(t):
            return False

        heap1 = list(s)
        heap2 = list(t)
        
        heapq.heapify(heap1)
        heapq.heapify(heap2)

        while heap1:
            if heapq.heappop(heap1) != heapq.heappop(heap2):
                return False
        return True