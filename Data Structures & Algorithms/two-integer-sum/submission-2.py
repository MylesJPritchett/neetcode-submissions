
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # input: list of ints and a target
        # output: two indices of what ints add together to make the target

        # naive: nested loops going through every number and seeing what its sum is - n^2

        # other ideas: sort + two pointers, if result is too large move the right one down, if its too small move the left up - n log n
        # this doesnt work because we need locations of the original numbers. it only works for already sorted arrays

        seen = {}

        for i in range(len(nums)):
            
            if target - nums[i] in seen:
                return [seen[target-nums[i]], i]
            seen[nums[i]] = i


    
