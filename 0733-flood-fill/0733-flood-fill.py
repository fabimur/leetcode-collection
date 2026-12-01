class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc] == color:
            return image

        rows = len(image)
        cols = len(image[0])



        def dfs(row: int, col: int, old_color: int, new_color: int) -> None:
            if not( 0 <= row < rows and 0 <= col < cols and image[row][col] == old_color):
                return
            
            image[row][col] = new_color
            dfs(row, col+1, old_color, new_color)
            dfs(row+1, col, old_color, new_color)
            dfs(row, col-1, old_color, new_color)
            dfs(row-1, col, old_color, new_color)

        

        dfs(sr, sc, image[sr][sc], color)
        return image
        