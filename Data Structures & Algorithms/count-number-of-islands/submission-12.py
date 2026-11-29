class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # dfs
        rows, cols = len(grid), len(grid[0])
        visit = set()

        def dfs(r, c):
            if r < 0 or r == rows or c < 0 or c == cols or (r, c) in visit or grid[r][c] != "1":
                return 
            visit.add((r, c))
            dfs(r, c + 1)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r - 1, c)
            
        
        res = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visit:
                    dfs(r, c)
                    res += 1
        return res




# def dfs(r, c):
#     # 1. 终止条件：越界 / 不符合条件 / 已访问
#     if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0' or (r, c) in visited:
#         return
#     # 2. 标记当前格子
#     visited.add((r, c))
#     # 3. 向四个方向递归
#     dfs(r + 1, c)
#     dfs(r - 1, c)
#     dfs(r, c + 1)
#     dfs(r, c - 1)

