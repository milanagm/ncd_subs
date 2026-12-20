class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0
        row, clmn = len(grid), len(grid[0])

        def get_area_size(r, c):
            size = 0 
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]): 
                return 0
            if grid[r][c] != 1:
                return 0

            size +=1
            grid[r][c] = 0
            size += get_area_size(r - 1, c) 
            size += get_area_size(r, c - 1)
            size += get_area_size(r, c + 1) 
            size += get_area_size(r + 1, c) 
            return size

        for r in range(row):
            for c in range(clmn):
                if grid[r][c] == 1:
                    new_size = get_area_size(r, c)
                    max_area = max(max_area, new_size) 

        return max_area
        