class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num = 0
        visited = set()
        def expand(cord):
            visited.add(cord)
            x,y = cord
            if grid[x][y] == "1":
                grid[x][y] = "0"
                if x+1 < len(grid) and (x+1,y) not in visited:
                    expand((x+1,y))
                if y+1 <len(grid[0]) and (x,y+1) not in visited:
                    expand((x,y+1))
                if x-1 >-1 and (x-1,y) not in visited:
                    expand((x-1,y))
                if y-1 >-1 and (x,y-1) not in visited:              
                    expand((x,y-1))
            

            

        


        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    num+=1
                    expand((i,j))
        return num
        