class Solution:
    def trap(self, height: List[int]) -> int:
        stack = []
        res = 0

        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                bottom = height[stack.pop()]
                if stack:
                    h = min(height[i], height[stack[-1]]) - bottom
                    w = i - stack[-1] - 1
                    res += h * w
            stack.append(i)
        
        return res