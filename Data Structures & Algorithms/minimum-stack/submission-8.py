class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = None

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.minimum = val
        else:
            self.stack.append(val - self.minimum)
            self.minimum = min(val, self.minimum)

    def pop(self) -> None:
        encoded = self.stack.pop()
        if encoded < 0:
            self.minimum -= encoded

    def top(self) -> int:
        encoded = self.stack[-1]
        if encoded > 0:
            return encoded + self.minimum
        return self.minimum

    def getMin(self) -> int:
        return self.minimum
