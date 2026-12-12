class Solution:
    def mySqrt(self, x: int) -> int:
        

        # min = 0, max = x
        # binary search over results

        low, high = 0, x
        while low < high:
            mid = (low + high + 1) // 2
            if mid * mid > x:
                high = mid - 1
            elif mid * mid <= x:
                low = mid
        
        return low

 