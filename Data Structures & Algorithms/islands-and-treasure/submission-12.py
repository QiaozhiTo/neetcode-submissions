class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        visit = set()

        def bfs(r, c):
            if r < 0 or r == rows or c < 0 or c == cols or grid[r][c] == -1 or (r, c) in visit:
                return
            q.append((r, c))
            visit.add((r, c))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0 and (r, c) not in visit:
                    q.append((r, c))
                    visit.add((r, c))

        dist = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                bfs(r, c + 1)
                bfs(r, c - 1)
                bfs(r + 1, c)
                bfs(r - 1, c)
            dist += 1


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        visit = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0 and (r, c) not in visit:
                    q.append((r, c))
                    visit.add((r, c))

        dist = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                for dr, dc in directions:
                    row, col = dr + r, dc + c
                    if (
                        row < 0
                        or row == rows
                        or col < 0
                        or col == cols
                        or grid[row][col] == -1
                        or (row, col) in visit
                    ):
                        continue
                    q.append((row, col))
                    visit.add((row, col))
            dist += 1
