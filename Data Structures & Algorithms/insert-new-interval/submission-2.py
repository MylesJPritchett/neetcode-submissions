class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        # entirely before: old.end < new.start

        # entirely after: old.start > new.end

        # overlap: old.end >= new.start AND old.start <= new.end

        processedIntervals = []
        usedNewInt = False
        
        for i in range(0, len(intervals)):
            if not usedNewInt and intervals[i][1] >= newInterval[0] and intervals[i][0] <= newInterval[1]:
                # overlap
                newInterval[0] = min(intervals[i][0], newInterval[0])
                newInterval[1] = max(intervals[i][1], newInterval[1])
               
            elif intervals[i][0] > newInterval[1] and not usedNewInt:
                # after
                processedIntervals.append(newInterval)
                usedNewInt = True
                processedIntervals.append(intervals[i])
            else:
                # before
                processedIntervals.append(intervals[i])
        if not usedNewInt:
            processedIntervals.append(newInterval)
        
        return processedIntervals