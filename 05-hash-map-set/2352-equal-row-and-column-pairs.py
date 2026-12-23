class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count = 0
        n=len(grid)
        for i in range(n):
            for j in range(n):
                column=[]
                for k in range(n):
                    column.append(grid[k][j])
                if grid[i]==column:
                    count=count+1
        return count