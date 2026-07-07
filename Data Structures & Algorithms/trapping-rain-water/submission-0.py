class Solution:
    def trap(self, h: List[int]) -> int:
        # water at index i if l and r are taller
        # min(h[l], h[r]) - h[i] if l and r > i

        # iterate thru array, every i do a expanding 2 pointer
        # till l and r > i, then calc and sum
        total = 0
        for i in range(len(h)):
            l, r, tallest_l, tallest_r = i, i, 0, 0
            while l >= 0:
                if h[l] > h[i]:
                    tallest_l = max(h[l], tallest_l)
                l -= 1
            if tallest_l <= h[i]:
                continue
            while r < len(h):
                if h[r] > h[i]:
                    tallest_r = max(tallest_r, h[r])
                r += 1
            if tallest_r <= h[i]:
                continue   
            total += min(tallest_r, tallest_l) - h[i]
        return total
