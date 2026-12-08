class Solution:

    # Time: O(n log n)
    # Size: O(1) 
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        prev = None

        for num in nums:
            if num == prev:
                return True
            else:
                prev = num
        
        return False