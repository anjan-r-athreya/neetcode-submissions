class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows = len(grid)
        cols = len(grid[0])
        currArea = 0

        def dfs(grid, r, c):
            nonlocal currArea

            if r >= rows or r < 0 or c >= cols or c < 0:
                return
            if grid[r][c] == 0:
                return
            grid[r][c] = 0
            currArea += 1

            directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
            
            for direction in directions:
                nr, nc = r + direction[0], c + direction[1]
                dfs(grid, nr, nc)

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    dfs(grid, row, col)

                    if currArea > maxArea: maxArea = currArea
                    currArea = 0
        
        return maxArea