from collections import defaultdict
# O(n) time, O(n) space
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # key = sorted word, value = list of words from the input
        groups = defaultdict(list)

        for string in strs:
            groups["".join(sorted(string))].append(string)

        return list(groups.values())

