class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        pairs = {')': '(', ']': '[', '}': '{'}
        stack = []
        result = 0

        for c in s:
            if c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    result += 1
            else:
                stack.append(c)

        return result + len(stack)
        