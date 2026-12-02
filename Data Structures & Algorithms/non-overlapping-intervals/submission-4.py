class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda i: i[1])

        start, end = intervals[0]
        count = 0

        for i in range(1, len(intervals)):
            if end > intervals[i][0]:
                # overlap
                
                count = count + 1
                
                
            else:
                end = intervals[i][1]
            
        
        return count
