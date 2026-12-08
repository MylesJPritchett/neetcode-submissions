class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        longest = nums[0]

        for i in range(len(nums)):
            if i > longest:
                return False
            longest = max(longest, nums[i] + i)

        return True