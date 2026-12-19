class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        res = 0
        curEnd = intervals[0][1]

        for interval in intervals[1:]:
            if curEnd > interval[0]:
                res += 1
                if curEnd > interval[1]:
                    curEnd = interval[1]
            else:
                curEnd = interval[1]
        return res