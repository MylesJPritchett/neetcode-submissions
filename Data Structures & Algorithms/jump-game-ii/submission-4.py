class Solution:
    def jump(self, nums: List[int]) -> int:
        
        # get the largest number that I can reach (taking into account its index as well so i + nums[i])

        farthest = 0
        current_end = 0
        jumps = 0

        for i in range(0, len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            print(farthest)
            if i == current_end:
                jumps += 1
                current_end = farthest
            
        return jumps
            

