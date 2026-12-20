class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for row in range(9):
            for col in range(9):
                c = board[row][col]

                if c == '.':
                    continue
                el = int(c)

                if el in rows[row] or el in cols[col] or el in squares[(row // 3, col // 3)]:
                    return False
                
                rows[row].add(el)
                cols[col].add(el)
                squares[(row // 3, col // 3)].add(el)
        
        return True