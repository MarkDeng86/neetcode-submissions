class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        ROW, COL = len(grid), len(grid[0])
        num_island = 0
        def search(r,c):
            if (r < 0 or r >= ROW or c < 0 or c >= COL or (r,c) in visited or grid[r][c] == '0'):
                return
            visited.add((r,c))

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                search(r + dr, c + dc)
            

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == '1' and (r,c) not in visited:
                    search(r,c)
                    num_island+=1
        
        return num_island

                    
