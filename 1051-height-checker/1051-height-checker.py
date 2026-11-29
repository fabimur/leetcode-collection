class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = sorted(heights)

        missmatch = 0

        for i in range(len(heights)):
            if heights[i] != expected[i]:
                missmatch += 1

        return missmatch
        