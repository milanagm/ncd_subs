class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        row, clm = len(grid), len(grid[0])

        def check_neighbours(r,c):
            if r < 0 or r >= row or c < 0 or c >= clm or grid[r][c] != "1":
                return
            grid[r][c] = "0"
            check_neighbours(r - 1, c) 
            check_neighbours(r + 1, c)  
            check_neighbours(r, c - 1)  
            check_neighbours(r, c + 1)

        for r in range(row):
            for c in range(clm):
                if grid[r][c] == "1": 
                    islands += 1
                    check_neighbours(r, c)
        
        return islands