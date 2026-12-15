class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_sum = nums[0]
        res = curr_sum

        for i in range(1, len(nums)):
            curr_sum = max(nums[i], nums[i] + curr_sum)
            res = max(res, curr_sum)
        
        return res