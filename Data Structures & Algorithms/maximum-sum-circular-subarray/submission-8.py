class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        global_max = global_min = nums[0]
        total_sum = max_sum = min_sum = 0

        for num in nums:
            total_sum += num

            max_sum = max(max_sum + num, num)
            global_max = max(global_max, max_sum)

            min_sum = min(min_sum + num, num)
            global_min = min(global_min, min_sum)
        
        if global_max < 0:
            return global_max
        return max(global_max, total_sum - global_min)