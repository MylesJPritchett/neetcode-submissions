class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # input: list of numbers
        # output: length of longest increasing subsequence, this means can delete but not re-order

        # strictly means > not >=
        # each number has 2 choices, either include or skip
        # this sounds like a dp problem

        # start each at 1, because they will all have a minimum of 1 len by including themselves
        # keep track of prev number for comparing
        # go from left to right, any large number has to be excluded or the end, and wont be including for others going forwards

        # dp[i] = max(dp[j] + 1, dp[i])

        # what I am missing is a case where it looks back on the previous

        tails = []

        for num in nums:
            lo, hi = 0, len(tails)
            while lo < hi:
                mid = (lo + hi) // 2
                if tails[mid] >= num:
                    hi = mid
                else:
                    lo = mid + 1
                
            if lo == len(tails):
                tails.append(num)
            else:
                tails[lo] = num

       
        return len(tails)