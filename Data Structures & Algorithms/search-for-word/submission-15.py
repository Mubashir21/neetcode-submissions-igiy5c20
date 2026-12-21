class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(board), len(board[0])
        
        def dfs(i, j, index):
            if index == len(word):
                return True
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or board[i][j] == "#" or board[i][j] != word[index]:
                return False
            board[i][j] = "#"
            for dx, dy in directions:
                x, y = i + dx, j + dy
                if dfs(x, y, index + 1):
                    board[i][j] = word[index]
                    return True
            board[i][j] = word[index]
            return False
        
        for i in range(ROWS):
            for j in range(COLS):
                if dfs(i, j, 0):
                    return True
        return False