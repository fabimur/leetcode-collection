class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row, col) -> int:
            if not(0 <= row < rows and 0 <= col < cols and grid[row][col] == 1):
                return 0
            
            grid[row][col] = 0
            size = 1
            size += dfs(row, col+1)
            size += dfs(row+1, col)
            size += dfs(row, col-1)
            size += dfs(row-1, col)

            return size



        max_area = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c))

        return max_area


        
        