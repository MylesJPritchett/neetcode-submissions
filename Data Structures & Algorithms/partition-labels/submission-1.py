from collections import defaultdict

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        # minimum has to be until the last place this letter is used
        # keep track of all other letters in between the first and last occurance of this first letter, and the new minimum is the last time all these letters are used

        # each letter is a unique thing
        # we can keep a map of when the first and last occourance of each letter occurs
        # then treat it like a combining meetings, so if we go from index 0-4 and 1-5 then these need to be merged

        letters = defaultdict(list)

        result = []        

        for i in range(0, len(s)):
            letters[s[i]].append(i)

        intervals = list(letters.values())
        start, end = intervals[0][0], intervals[0][-1]

        for positions in intervals[1:]:
            
            if end > positions[0]:
                # to be merged
                end = max(end, positions[-1])

                
            else:
                # no overlap, process the merged one and add it to the list
                result.append(end - start + 1)
                start = positions[0]
                end = positions[-1]

        result.append(end - start + 1)
        return result
        


