class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])

        dp = [[-1] * cols for _ in range(rows)]
        

        def dfs(row, col, prev_value) -> int:
            if not( 0 <= row < rows and 0 <= col < cols and prev_value < matrix[row][col]):
                return 0

            if dp[row][col] == -1:
                dp[row][col] = 1 + max(
                    dfs(row, col+1, matrix[row][col]),
                    dfs(row+1, col, matrix[row][col]),
                    dfs(row, col-1, matrix[row][col]),
                    dfs(row-1, col, matrix[row][col])
                )
            
            return dp[row][col]




        result = 0
        
        for row in range(rows):
            for col in range(cols):
                result = max(result, dfs(row, col, -1))

        return result

        