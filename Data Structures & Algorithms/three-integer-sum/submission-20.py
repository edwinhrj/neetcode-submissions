class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort, then 2 pointer
        # -1,-1,0,0,0,1,1,1
        # 0,0,0,0,0,0
        nums, res = sorted(nums, reverse=False), []
        for i in range(len(nums)):

            # boundary check
            if i + 2 >= len(nums):
                break

            # duplicate check
            if i - 1 >= 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:                    
                if nums[i] + nums[l] + nums[r] < 0:
                    l += 1
                    continue
                elif nums[i] + nums[l] + nums[r] > 0:
                    r -= 1
                else:
                    res.append([nums[i] , nums[l] , nums[r]])
                    l += 1
                    r -= 1

                    # duplicate check
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return res
        # -2,-1,0,1,2,3
                

