class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        # brute force
        if len(nums) == 1:
            return False
        for i in range(len(nums)):
            summ = nums[i]
            for j in range(i + 1, len(nums)):
                summ += nums[j]
                if summ % k == 0:
                    return True
        return False
