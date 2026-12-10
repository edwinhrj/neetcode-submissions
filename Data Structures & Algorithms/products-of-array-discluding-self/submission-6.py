class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # pre array: i = product of 0:i-1
        # post array: i = product of i+1:
        # final array: pre[i]*post[i]
        
        p, pre, post, res = 1, [1]*len(nums), [1]*len(nums), [1]*len(nums)
        for i in range(len(nums)):
            pre[i] = p
            p *= nums[i]
        p = 1
        for i in range(len(nums) - 1, -1, -1):
            post[i] = p
            p *= nums[i]
        # print(pre)
        # print(post)
        for i in range(len(nums)):
            res[i] = pre[i]*post[i]
        return res