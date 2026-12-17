class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == "+":
                x, y = stack.pop(), stack.pop()
                stack.append(y)
                stack.append(x)
                stack.append(x + y)
            elif op == "D":
                x = stack.pop()
                stack.append(x)
                stack.append(2 * x)
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        return sum(stack)