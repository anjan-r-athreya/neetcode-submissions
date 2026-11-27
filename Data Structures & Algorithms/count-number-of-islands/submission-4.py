from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0
        R = len(grid)
        C = len(grid[0])

        def dfs(grid, row, col):
            if row >= R or row < 0 or col >= C or col < 0:
                return
            
            if grid[row][col] == "0":
                return
            grid[row][col] = "0"
            
            directions = [(0,1), (1,0), (0,-1), (-1,0)]
            for direction in directions:
                nc, nr = col + direction[1], row + direction[0]
                dfs(grid, nr, nc)
        
        for i in range(R):
            for j in range(C):
                if grid[i][j] == "1": 
                    dfs(grid, i, j)
                    numIslands += 1
        
        return numIslands
            

"""
process:
define a bfs function within the overall function
- bfs will start from a land plot and propogate outwards
- each visited land plot will be marekd visted with a 0

loop through each land found and run bfs on it
"""