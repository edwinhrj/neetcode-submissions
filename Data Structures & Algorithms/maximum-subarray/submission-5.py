class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # kadanes algorithm
        # cant use a sliding window cuz theres no condition for stopping
        # deciding which side to pop

        currSum, res = nums[0], nums[0]
        for n in nums[1:]:
            if currSum < 0:
                currSum = n # start a fresh subarray at n
            else:
                currSum += n # just add to a + prev running total
            res = max(currSum, res)
        return res
