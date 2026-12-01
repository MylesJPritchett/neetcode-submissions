"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        if len(intervals) <= 1:
            return True
        intervals.sort(key=lambda i: i.start)
        latest = intervals[0].end
        for i in range(1, len(intervals)):
            if latest > intervals[i].start:
                return False
            
            latest = max(latest, intervals[i].end)
            print(latest)
        return True