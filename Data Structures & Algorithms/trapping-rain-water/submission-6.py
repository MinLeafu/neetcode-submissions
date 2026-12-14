class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        max_left = max_right = 0
        res = 0

        while r - l >= 2:
            max_left = max(max_left, height[l])
            max_right = max(max_right, height[r])

            if max_left <= max_right:
                l += 1
                if min(max_left, max_right) > height[l]:
                    res += min(max_left, max_right) - height[l]
            else:
                r -= 1
                if min(max_left, max_right) > height[r]:
                    res += min(max_left, max_right) - height[r]
        
        return res