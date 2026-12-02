from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        composition = defaultdict(list)
        for string in strs:
            start = [0]*26
            for char in string:
                start[ord(char)-ord("a")]+=1
            start = tuple(start)
            composition[start].append(string)
        return list(composition.values())

            
