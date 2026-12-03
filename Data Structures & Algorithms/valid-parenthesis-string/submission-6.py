class Solution:
    def checkValidString(self, s: str) -> bool:
        # rules: 
        # if odd number of characters, an odd number of * has to be empty string
        # must be equal amount of ( and ), with the amount of * as max buffer - if 6 ( and 3 ) with only 2 * this cant be valid
        # the ) is a wall, if there is ever an odd ) when we are reading left to right this is a fail
        # I could see how many asterisks need to be used as right or left as going through

        low, high = 0, 0

        for c in s:
            if c == "(":
                low += 1
                high += 1
            elif c == ")":
                low -= 1
                high -= 1
            else:
                low -= 1
                high += 1
            
            if high < 0:
                return False

            low = max(low, 0)

        if low == 0 and high >= 0:
            return True
        else:
            return False
