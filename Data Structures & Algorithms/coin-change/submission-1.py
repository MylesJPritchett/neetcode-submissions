class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # observations:
        # dont neccesarily start with largest. [1, 6, 10] with amount 12. answer should be 2x6 but starting with largest is 10+2x1 = 3
        # if a coin is larger than amount ignore that coin
        # if a coin is smaller than another one it is a direct multiple of and amount is larger than this same coin dont pick the smaller one

        # [1, 6, 10] with amount 12.
        # if first coin 10 -> 2 left
        # if first coin 6 -> 6 left
        # if first coin 1 -> 11 left

        # 2
        # next coin 1 -> 1 left

        # 6
        # next coin 6 -> complete

        # 11
        # next coin 10 -> 1 left
        # next coin 6 -> 5 left
        # next coint 1 -> 10 left

        # 1
        # next coin 1 -> complete

        # base cases:
        # if only 1 coin and amount cannot be divided up cleanly into this then -1
        # if amount = 0 return 0
        # if amount < smallest coin return -1
        # if amount = any coin then return 1


        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], 1 + dp[i-coin])
            
        return -1 if dp[amount] == float('inf') else dp[amount]

        