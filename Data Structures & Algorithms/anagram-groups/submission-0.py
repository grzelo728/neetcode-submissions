from collections import defaultdict
from string import ascii_lowercase

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        strs_dict_list = defaultdict(list)

        for string in strs:                # dla każdego łancucha w liście

            counter = defaultdict(int)         # słownik do zliczania powtórzeń liter anagramów
            
            for i in string:     # po i w długości anagramu
                counter[i]+=1
            
            key = tuple(counter[c] for c in ascii_lowercase)
            strs_dict_list[key].append(string)
 

        return list(strs_dict_list.values())
 
 