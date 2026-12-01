class Solution:
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)]  # row ka chowkidar
        cols = [set() for _ in range(9)]  # column ka chowkidar
        boxes = [set() for _ in range(9)]  # dabbe ka chowkidar
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                if v == ".":  # khaali cell: skip
                    continue
                b = (r // 3) * 3 + c // 3  # dabba number 0..8
                if v in rows[r] or v in cols[c] or v in boxes[b]:
                    return False  # kisi register mein pehle se hai
                rows[r].add(v)
                cols[c].add(v)
                boxes[b].add(v)
        return True
