from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        numIslands = 0

        def dfs(grid, row, col):
            if row >= ROWS or row < 0 or col >= COLS or col < 0:
                return
            
            if grid[row][col] == "0": return    
            grid[row][col] = "0"

            directions = [(1,0), (-1,0), (0,1), (0,-1)]
            for direction in directions:
                nr, nc = row + direction[0], col + direction[1]
                dfs(grid, nr, nc)
        
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == "1":
                    dfs(grid, row, col)
                    numIslands += 1

        return numIslands
            

"""
process:
define a bfs function within the overall function
- bfs will start from a land plot and propogate outwards
- each visited land plot will be marekd visted with a 0

loop through each land found and run bfs on it
"""