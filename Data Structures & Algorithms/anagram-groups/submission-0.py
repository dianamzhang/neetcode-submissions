class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freqMap = {}

        for word in strs:
            freqArr = [0] * 26;
            for char in word:
                freqArr[ord(char) - ord('a')] += 1

            key = tuple(freqArr)
            if key not in freqMap:
                freqMap[key] = []
            freqMap[key].append(word)
        
        return list(freqMap.values())