from collections import Counter

class Solution:
    def leastBricks(self, wall: list[list[int]]) -> int:
        rows = len(wall)
        gaps = Counter()

        for row in wall:
            col = 0
            for brick in row[:-1]:
                col += brick
                gaps[col] += 1

        return rows - max(gaps.values(), default=0)