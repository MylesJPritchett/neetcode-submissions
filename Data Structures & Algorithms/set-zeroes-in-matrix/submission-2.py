

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        # input: 2d matrix array of ints
        # output: 2d matrix array of ints, where any 0 makes the whole row and column = 0

        # dont want to modify matrix while we are still looking through it
        # I want to somehow store the rows and columns that have 0 in it
        # or I can modify it in the matrix and then skip processing these rows or columns next, but then if there was a real 0 in there theres no way to propogate that, so that cant work

        zeroCol = False
        ROWS = len(matrix)
        COLS = len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                
                if matrix[r][c] == 0:
                    matrix[r][0] = 0
                    if c == 0:
                        zeroCol = True
                    else:
                        matrix[0][c] = 0
                    

        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        if matrix[0][0] == 0:
            for c in range(COLS):
                matrix[0][c] = 0

        if zeroCol:
            for r in range(ROWS):
                matrix[r][0] = 0

        

        
    
