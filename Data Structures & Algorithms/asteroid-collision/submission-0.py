class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        res = []

        for asteroid in asteroids:
            if asteroid > 0:
                stack.append(asteroid)
            else:
                while stack and stack[-1] < -asteroid:
                    stack.pop()
                
                if not stack:
                    res.append(asteroid)
                elif stack[-1] == -asteroid:
                    stack.pop()

        res.extend(stack)
        return res