class Solution:
    def canJump(self, nums: List[int]) -> bool:

        longest = nums[0]
        
        for i in range(1, len(nums)):
           
            if i > longest:
                return False
            longest = max(longest, nums[i]+i)
        
        return True