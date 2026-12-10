class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort first,
        # [1,2], [1,4], [2,4]
        intervals = sorted(intervals, key=lambda x: (x[0], x[1]))
        curr, remove = intervals[0], 0
        for i in range(1, len(intervals)):
            # if overlapping, 
            if curr[0] < intervals[i][1] and curr[1] > intervals[i][0]:
                # remove the overlapping interval w larger END point since it has higher chance 
                # to overlap w wtv is next (this keeps our removal to a minimum)
                if curr[1] >= intervals[i][1]:
                    curr = intervals[i]
                remove += 1
                continue
            curr = intervals[i]
                 
        return remove