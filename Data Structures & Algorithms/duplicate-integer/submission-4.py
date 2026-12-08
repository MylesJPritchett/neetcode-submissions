class Solution:

    # Time: O(n)
    # Size: O(n) 
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        
        return False

        return len(seen) < len(nums)