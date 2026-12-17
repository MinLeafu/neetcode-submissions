class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        res = 0

        for op in operations:
            if op == "+":
                x = stack.pop()
                y = stack[-1]

                stack.append(x)
                stack.append(x + y)
                res += x + y

            elif op == "D":
                stack.append(2 * stack[-1])
                res += 2 * stack[-1]

            elif op == "C":
                res -= stack.pop()

            else:
                stack.append(int(op))
                res += int(op)

        return sum(stack)