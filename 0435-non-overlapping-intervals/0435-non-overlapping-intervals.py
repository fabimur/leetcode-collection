class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda interval: interval[0])

        removals = 0
        end_kept = intervals[0][1]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            
            if start < end_kept:
                removals += 1
                end_kept = min(end, end_kept)
            else:
                end_kept = end
            
        return removals
