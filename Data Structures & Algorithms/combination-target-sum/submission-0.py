class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        # either we can choose to use a number or skip it
        # if we go over the target we discard this tree
        # if we equal the number we add to result
        # if we are under the number we keep going

        result = []

        def dfs(i, combo, total):

            if total == target:
                result.append(combo)
                return
            
            if total > target or i >= len(nums):
                return 

            dfs(i, combo + [nums[i]], total + nums[i])
            dfs(i + 1, combo, total)

        dfs(0, [], 0)
        return result

