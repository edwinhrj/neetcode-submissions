class Solution:
    def mySqrt(self, x: int) -> int:
        # binary search thru a range of numbers
        l, r, smallest_possible_valid_num = 1, x, 0
        while l <= r:
            num = (r + l) // 2
            if num * num == x:
                return num
            elif num * num > x:
                r = num - 1
            else: # possible to be correct num that is rounded down
                smallest_possible_valid_num = num
                l = num + 1
        return smallest_possible_valid_num