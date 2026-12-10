class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        count = [0] * 10000

        for i in range(abs(a)):
            if a > 0:
                count.append(i)
            if a < 0:
                count.pop(i)


        for j in range(abs(b)):
            if b > 0:
                count.append(j)
            if b < 0:
                count.pop(j)

        return len(count) - 10000