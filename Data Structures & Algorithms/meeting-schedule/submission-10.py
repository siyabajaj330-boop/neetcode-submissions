"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        # Algo:
        # if we sort the meetings,
        # we can easily determine if the next one
        # conflicts with the previous one

        if len(intervals) == 0:
            return True 

        intervals.sort(key = lambda i: i.start)
        prevStart = intervals[0].start
        prevEnd = intervals[0].end

        for i in range (1, len(intervals)):
            currInt = intervals[i]
            start = currInt.start
            end = currInt.end

            if start < prevEnd:
                return False
            
            prevStart = start
            prevEnd = end

        return True


