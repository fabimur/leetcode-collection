class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        rows = len(heights)
        cols = len(heights[0])
        result = []

        atlantic = set()
        pacific = set()


        def dfs(row: int, col: int, prev_height: int, visited: set) -> None:
            if not( 0 <= row < rows and 0 <= col < cols and heights[row][col] >= prev_height and (row,col) not in visited):
                return
            
            visited.add((row,col))

            dfs(row, col+1, heights[row][col], visited)
            dfs(row+1, col, heights[row][col], visited)
            dfs(row, col-1, heights[row][col], visited)
            dfs(row-1, col, heights[row][col], visited)
        


        for row in range(rows):
            dfs(row, 0, 0, pacific)
            dfs(row, cols-1, 0, atlantic)
        
        for col in range(cols):
            dfs(0, col, 0, pacific)
            dfs(rows-1, col, 0, atlantic)



        for cell in atlantic:
            if cell in pacific:
                result.append(cell)

        return result