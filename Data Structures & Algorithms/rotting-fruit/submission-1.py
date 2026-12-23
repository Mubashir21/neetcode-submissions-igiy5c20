class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[0, 1], [0,-1], [-1, 0], [1, 0]]
        time = 0
        q = deque()
        fresh = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        while fresh and q:
            for _ in range(len(q)):
                i, j = q.popleft()
                for dx, dy in dirs:
                    x, y = i + dx, j + dy
                    if x >= 0 and x < ROWS and y >= 0 and y < COLS and grid[x][y] == 1:
                        grid[x][y] = 2
                        fresh -= 1
                        q.append((x, y))
            time += 1
        return -1 if fresh else time