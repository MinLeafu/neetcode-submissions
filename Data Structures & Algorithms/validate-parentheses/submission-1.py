class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {")": "(", "}": "{", "]": "["}
        stack = []
        
        for b in s:
            if b in brackets.values():
                stack.append(b)
            else:
                if not stack or stack.pop() != brackets[b]:
                    return False

        if not stack:
            return True
        return False