class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row, clmn = len(grid), len(grid[0])
        tresures = set()
        # alle 0er herausfinden 
        for i in row: 
            for j in clmn: 
                if grid[i][j] == 0:
                    tresures.add(grid[i][j])

        def min_val(r, c):
            if grid[r][c] in tresures:
                return 0
            steps = 1
            up_steps += min_val(i,j)
            up_steps += min_val(i,j)
            up_steps += min_val(i,j)


        # pro zelle: 
        for i in row: 
            for j in clmn: 
                grid[i][j] = min_val(i,j)
        
        return grid