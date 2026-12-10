class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # set to remove duplicates, then sort
        # 2,3,4,5,10,20,21,22
        # then sliding window 
        nums = sorted(set(nums), reverse=False)
        l, count = 0, 1
        for r in range(1, len(nums)):
            if nums[r] - nums[r - 1] == 1:
                count = max(count, r - l + 1)
            else:
                l = r
        return count if nums else 0
        
