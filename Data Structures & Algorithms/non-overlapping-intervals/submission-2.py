class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda i: i[0])

        # sort by start
        # the one to remove should be the one that clashes with the most other ones. one thing could be the largest one as its the most likely to clash, but this isnt neccessarily true. it could be the first one as well because if it is 1-9 and the rest are 2-3 4-5 6-7 then removing the first one gets the most
        
        # maybe some sort of hash map for how many each interval overlaps with, and the number that need to be removed is the higest count of overlaps. this doesnt even need to be a hashmap

        start, end = intervals[0]
        count = 0

        for i in range(1, len(intervals)):
            if end > intervals[i][0]:
                # overlap
                
                count = count + 1
                end = min(end, intervals[i][1])
                
            else:
                end = intervals[i][1]
            
        
        return count
