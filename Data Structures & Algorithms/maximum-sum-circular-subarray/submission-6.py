class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        max_sum = min_sum = nums[0]
        total_sum = global_max = global_min = 0

        for i in range(n):
            total_sum += nums[i]

            global_max = max(global_max + nums[i], nums[i])
            max_sum = max(max_sum, global_max)

            global_min = min(global_min + nums[i], nums[i])
            min_sum = min(min_sum, global_min)
        
        if max_sum < 0:
            return max_sum
        return max(max_sum, total_sum - min_sum)