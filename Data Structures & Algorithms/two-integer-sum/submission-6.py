class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        # val: idx
        for i, n in enumerate(nums):
            if i != 0:
                if (target - n) in d:
                    return [d[target - n], i]
            d[n] = i
        
