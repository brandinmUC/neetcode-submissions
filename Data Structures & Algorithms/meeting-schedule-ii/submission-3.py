"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0 
        
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])

        m_ct, ct =  0, 0
        s, e = 0, 0
        while s < len(intervals) and e < len(intervals):
            s_val, e_val = start[s], end[e]
            if s_val < e_val:
                s += 1
                ct += 1
            else:
                e += 1
                ct -= 1
            m_ct = max(m_ct, ct)
        return m_ct
