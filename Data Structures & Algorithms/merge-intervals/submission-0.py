class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # loop thru intervals and apply interval logic merging
        # return res

        # [1,2], [2,100], [55,99], [101, 105]
        # [1,100], [101, 105]

        # sort based on first key first, then apply merging loigc
        # if new[1] < curr[0], append new; new = curr
        # if new[0] > curr[1], append curr -> this shouldnt be the case since i sorted
        # if new[0] <= curr[1] and new[1] >= curr[0]; new = merged
        # end of loop; append new

        intervals = sorted(intervals, key=lambda x: x[0], reverse=False)
        new, res = intervals[0], []
        for i in range(len(intervals)):
            curr = intervals[i]
            if new[1] < curr[0]:
                res.append(new)
                new = curr
            if new[0] <= curr[1] and new[1] >= curr[0]:
                # merge
                new = [min(new[0], curr[0]), max(new[1], curr[1])]
        res.append(new)
        return res