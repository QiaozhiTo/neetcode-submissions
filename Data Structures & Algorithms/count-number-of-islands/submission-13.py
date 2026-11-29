# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         # dfs
#         rows, cols = len(grid), len(grid[0])
#         visit = set()

#         def dfs(r, c):
#             if r < 0 or r == rows or c < 0 or c == cols or (r, c) in visit or grid[r][c] != "1":
#                 return 
#             visit.add((r, c))
#             dfs(r, c + 1)
#             dfs(r, c - 1)
#             dfs(r + 1, c)
#             dfs(r - 1, c)

        
#         res = 0
#         for r in range(rows):
#             for c in range(cols):
#                 if grid[r][c] == "1" and (r, c) not in visit:
#                     dfs(r, c)
#                     res += 1
#         return res


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # bfs
        rows, cols = len(grid), len(grid[0])
        directions =[[1, 0], [-1, 0], [0, 1], [0, -1]]
        
        res = 0

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            grid[r][c] = "0"
            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    for dr, dc in directions:
                        nr, nc = dr + r, dc + c
                        if nr < 0 or nr == rows or nc < 0 or nc == cols or grid[nr][nc] == "0":
                            continue
                        q.append((nr, nc))
                        grid[nr][nc] = "0"
            return 1

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    res += bfs(r, c)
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

