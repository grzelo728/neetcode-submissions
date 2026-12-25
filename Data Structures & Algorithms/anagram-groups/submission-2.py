from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap = defaultdict(list)

        for string in strs:
            sortedString = "".join(sorted(string))
            hashmap[sortedString].append(string)
        return list(hashmap.values())