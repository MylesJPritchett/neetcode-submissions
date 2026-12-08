class Solution:

    # Time: O(n)
    # Size: O(n) 
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []

        for num in nums:
            if num in seen:
                return True
            else:
                seen.append(num)
        
        return False