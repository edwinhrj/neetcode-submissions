class Solution:
    def insert(self, intervals: List[List[int]], new: List[int]) -> List[List[int]]:
        # res = []
        # loop thru intervals, 
        # need to compare newInterval w currInterval in list,
        # if new[1] < first one[1], just append new to start
        # if new[0] > last one[0], just append new to end

        # in between cases:
        # if new[0] <= curr[1] and new[1] >= curr[0] -> need to merge tgt by taking min(0), max(1)
        # carry on testing this newInterval


        res = []
        for i in range(len(intervals)):
            curr = intervals[i]

            if new[1] < curr[0]:
                res.append(new)
                res.extend(intervals[i:])
                return res
            if new[0] > curr[1]:
                res.append(curr)
            
            # in btw curr, merge
            if new[1] >= curr[0] and new[0] <= curr[1]:
                # merge
                new = [min(new[0], curr[0]), max(new[1], curr[1])]
                continue    

        res.append(new)            
        return res
        

