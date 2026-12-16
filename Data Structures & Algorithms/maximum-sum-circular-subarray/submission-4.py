class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        n = len(nums)
        curr_max = curr_min = nums[0]
        total_sum = max_sum = min_sum = 0

        for i in range(n):
            total_sum += nums[i]

            max_sum = max(max_sum + nums[i], nums[i])
            curr_max = max(curr_max, max_sum)

            min_sum = min(min_sum + nums[i], nums[i])
            curr_min = min(curr_min, min_sum)
        
        if curr_max < 0:
            return curr_max
            
        return max(curr_max, total_sum - curr_min)