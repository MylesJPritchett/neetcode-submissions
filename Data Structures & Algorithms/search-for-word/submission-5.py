class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # dfs to find the word
        # each node should be added to a seen set
        # each node can only connect to its neighbours

        # base cases:
        # cell not contain letter = False
        # end of word = True
        # letter found = dfs(remainingLetters, cell[+1][-1]) (for all neighbours)

        # remainingLetters = CAT
        # cell = (1, 2)
        
        
        
        def dfs(remainingLetters, cell):
            
            if len(remainingLetters) == 0:
                return True

            
            r, c = cell

            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]):
                return False

            if board[r][c] != remainingLetters[0]:
                return False

            
            board[r][c] = "#"
            rest = remainingLetters[1:]
            found = (dfs(remainingLetters[1:], (r+1, c)) or
                    dfs(remainingLetters[1:], (r-1, c)) or
                    dfs(remainingLetters[1:], (r, c+1)) or
                    dfs(remainingLetters[1:], (r, c-1)))
            board[r][c] = remainingLetters[0]
            return found

        if len(word) > len(board) * len(board[0]):
            return False

        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(word, (r, c)):
                    return True

        return False
        