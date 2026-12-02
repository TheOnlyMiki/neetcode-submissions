class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        m, n = len(grid), len(grid[0])

        def dfs(i, j):

            grid[i][j] = 0

            count = 1

            for a,b in [(1,0),(0,1),(-1,0),(0,-1)]:
                x,y = i+a, j+b

                if 0 <= x < m and 0 <= y < n and grid[x][y] == 1:
                    count += dfs(x, y)

            return count

        output = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    output = max(output, dfs(i,j))

        return output
        