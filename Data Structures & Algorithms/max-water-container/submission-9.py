class Solution:
    def maxArea(self, h: List[int]) -> int:
        # 2 pointer
        # the smaller bar will increment, if both same height, dont increment
        l, r, res = 0, len(h) - 1, 0
        while l < r:
            res = max(res, min(h[l], h[r]) * (r - l))
            if h[l] < h[r]:
                l += 1
            elif h[l] > h[r]:
                r -= 1
            else:
                l += 1
                r -= 1
        return res