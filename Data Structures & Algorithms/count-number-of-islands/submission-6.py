class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(grid, row, col):
            nonlocal numIslands

            if row >= rows or row < 0 or col >= cols or col < 0:
                return
            
            if grid[row][col] == "0":
                return

            grid[row][col] = "0"
            directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
            
            for direction in directions:
                nr, nc = row + direction[0], col + direction[1]
                dfs(grid, nr, nc)
        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    dfs(grid, row, col)
                    numIslands += 1
        
        return numIslands