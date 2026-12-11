class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        for i in board:
            seen_row = set()
        
            for j in i:
                if j == '.':
                    continue
                if j in seen_row:
                    return False
                if j not in seen_row:
                    seen_row.add(j)
            
        
        # check column
        
        for i in range(len(board)):
            seen_col = set()
            for j in range(len(board)):
                if board[j][i] == '.':
                    continue
                if board[j][i] in seen_col:
                    return False
                else:
                    seen_col.add(board[j][i])
        

        # check 3x3 grid
        seen_square = { (0,0): set(), (0,1): set(), (0,2): set(),
                        (1,0): set(), (1,1): set(), (1,2): set(),
                        (2,0): set(), (2,1): set(), (2,2): set()}
        for i in range(9):
            for j in range(9):
                row = i//3
                col = j//3
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen_square[(row,col)]:
                    return False
                else:
                    seen_square[(row,col)].add(board[i][j])
                
        return True
                
        
