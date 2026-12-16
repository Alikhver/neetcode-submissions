class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            line = set()

            for j in range(len(board)):
                el = board[i][j]
                print(el)

                if el in line:
                    return False
                
                
                if el != '.': line.add(el) 
            
            print(line)
        print("rows good")

        
        for i in range(len(board)):
            col = set()

            for j in range(len(board)):
                el = board[j][i]

                if el in col:
                    return False
                
                if el != '.': col.add(el)
            
            print(col)

        square = set()

        for square_num in range(9):
            start_i = square_num // 3 * 3
            start_j = square_num % 3 * 3

            for i in range(3):
                for j in range(3):
                    el = board[start_i + i][start_j + j]

                    if el in square :
                        return False
                    
                    if el != '.': square.add(el)
            
            square = set()

        return True

