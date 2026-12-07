

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        # input: 2d matrix array of ints
        # output: 2d matrix array of ints, where any 0 makes the whole row and column = 0

        # dont want to modify matrix while we are still looking through it
        # I want to somehow store the rows and columns that have 0 in it
        # or I can modify it in the matrix and then skip processing these rows or columns next, but then if there was a real 0 in there theres no way to propogate that, so that cant work

        zeroRows = set()
        zeroCols = set()
        ROWS = len(matrix)
        COLS = len(matrix[0])

        for r in range(ROWS):
            for c in range(COLS):
                
                if matrix[r][c] == 0:
                    zeroRows.add(r)
                    zeroCols.add(c)

        for r in range(ROWS):
            for c in range(COLS):
                if r in zeroRows or c in zeroCols:
                    matrix[r][c] = 0
    
