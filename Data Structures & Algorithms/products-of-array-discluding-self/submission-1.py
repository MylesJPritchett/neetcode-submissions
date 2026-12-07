class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # input: array of numbers
        # output: array of numbers, with output[i] being all other input multiplied except input[i]

        # naive way: nested loops through the numbers twice. O(n^2)

        # result = []

        # for i in range(len(nums)):
        #    answer = 1

        #    for j in range(len(nums)):
        #        if i == j:
        #            continue
        #        else:
        #            answer *= nums[j]
        #    
        #    result.append(answer)
        
        # return result
            
        left, right = [1] * len(nums), [1] * len(nums)
        result = []

        for i in range(1, len(nums)):
            left[i] = left[i-1] * nums[i-1]
        
        for j in range(len(nums)-2, -1, -1):
            right[j] = right[j+1] * nums[j+1]

        for i in range(len(nums)):
            result.append(left[i] * right[i])

        return result
