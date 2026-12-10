from collections import defaultdict
# O(n) time, O(n) space
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # key = sorted word, value = list of words from the input
        groups = defaultdict(list)

        for string in strs:
            count = [0] * 26
            for c in string:
                count[ord(c)-ord("a")] += 1
            
            groups[tuple(count)].append(string)

        return list(groups.values())

