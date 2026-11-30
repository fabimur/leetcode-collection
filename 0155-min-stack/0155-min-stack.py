class MinStack:

    def __init__(self):
        N = 3 * 10 ** 4
        self.stack = [0] * N
        self.mins = [0] * N      # mins[i] = mínimo de stack[0..i]
        self.size = 0

    def push(self, value: int) -> None:
        if self.size == 0:
            current_min = value
        else:
            current_min = min(value, self.mins[self.size - 1])
        self.stack[self.size] = value
        self.mins[self.size] = current_min
        self.size += 1

    def pop(self) -> None:
        self.size -= 1

    def top(self) -> int:
        return self.stack[self.size - 1]

    def getMin(self) -> int:
        return self.mins[self.size - 1]