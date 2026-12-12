class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # first off I would create the rotated array as a new array, and then update the og one

        n = len(nums)

        result = [0] * n

        for i in range(n):
            result[(i+k)%n] = nums[i]

        

        for j in range(n):
            nums[j] = result[j]
