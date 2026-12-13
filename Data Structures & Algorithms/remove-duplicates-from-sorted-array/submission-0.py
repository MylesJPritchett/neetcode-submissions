class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # input: array of sorted nums
        # output: remove duplicates in place, return k len of nums

        insert = 1

        for search in range(1, len(nums)):
            if nums[search] != nums[insert - 1]:
                nums[insert] = nums[search]
                insert += 1
        
        return insert