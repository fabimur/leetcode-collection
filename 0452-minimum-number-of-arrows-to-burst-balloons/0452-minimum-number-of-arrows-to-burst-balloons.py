class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x: x[1])

        arrows = 0
        arrow_x = float("-inf")

        for start, end in points:
            if arrow_x < start:
                arrows += 1
                arrow_x = end
        
        return arrows