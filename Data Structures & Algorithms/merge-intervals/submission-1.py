class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # touch is overlapping
        if len(intervals) == 0:
            return intervals
        
        # sort by first key first
        intervals = sorted(intervals, key=lambda x: x[0], reverse=False)

        new, res = intervals[0], []
        for curr in intervals[1:]:
            if new[1] >= curr[0]:
                # overlap
                new = [min(new[0], curr[0]), max(new[1], curr[1])]
            # no overlap
            else:
                res.append(new)
                new = curr
        res.append(new)
        return res
                
            