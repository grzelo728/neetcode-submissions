class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            encoded+=(str(len(string))+"#"+string)
        return encoded

    def decode(self, s: str) -> List[str]:

        result = []
        i = 0

        while i < len(s):               # find every start placeholders 
            j = s.find("#", i)          # legth of the word is between start and stop
            length = int(s[i:j])        # legth is a 
            start = j + 1 
            end = start + length
            result.append(s[start:end])
            i = end
        return result

    