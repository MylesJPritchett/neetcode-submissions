class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        farthest = nums[0]

        for i in range(0, len(nums)):
            if farthest < i:
                return False
            
            farthest = max(farthest, i + nums[i])
        
        return True