class Solution:
    def tribonacci(self, n: int) -> int:
        # input: int n, the amount that we are counting to
        # output: int Tn, if we add up the 3 preceeding numbers and repeat until we get to n

        # edge cases:
        # n = 0 = 0, n = 1 = 1, n = 2 = 1

        # O(n) time, max of 37 is reasonable
        # O(1) space, store 4 variables
        one, two, three = 0, 1, 1

        if n == 0:
            return one
        elif n == 1:
            return two
        elif n == 2:
            return three

        for i in range(2, n):
            iValue = one + two + three
            one = two
            two = three
            three = iValue
        
        return three

        