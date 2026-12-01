class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row, col) -> None:
            if not(0 <= row < rows and 0 <= col < cols and grid[row][col] == "1"):
                return
            
            grid[row][col] = "0"
            dfs(row, col+1)
            dfs(row+1, col)
            dfs(row, col-1)
            dfs(row-1, col)


        num_islands = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    num_islands += 1
                    dfs(r, c)

        return num_islands