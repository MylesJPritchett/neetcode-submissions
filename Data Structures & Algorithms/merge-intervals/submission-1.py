class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        

        # first thought is to sort the intervals, then keep track of the start of the interval if it clashes

        # rule for overlap is: a.end <= b.start and a.start <= b.end

        intervals.sort(key = lambda i: i[0])

        start, end = intervals[0]
        processedIntervals = []

        for i in range(1, len(intervals)):
            if end >= intervals[i][0] and start <= intervals[i][1]:
                # needs merging
                start = min(start, intervals[i][0])
                end = max(end, intervals[i][1])
            else:
                # doesnt need merging
                
                processedIntervals.append([start, end])
                start, end = intervals[i]

        # need to add the merged one at the end after been through all the possible merged ones. but this only works if there is one continuous merge
        processedIntervals.append([start, end])
        
        return processedIntervals