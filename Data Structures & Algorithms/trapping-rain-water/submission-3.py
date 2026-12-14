class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = [0] * len(height)
        tallest = 0
        for i in range(1, len(height) - 1):
            tallest = max(tallest, height[i - 1])
            prefix[i] = tallest

        suffix = [0] * len(height)
        tallest = 0
        for i in range(len(height) - 2, 0, -1):
            tallest = max(tallest, height[i + 1])
            suffix[i] = tallest
        
        res = 0
        for i in range(1, len(height) - 1):
            volume = min(prefix[i], suffix[i])
            if volume - height[i] > 0:
                res += volume - height[i]
        return res