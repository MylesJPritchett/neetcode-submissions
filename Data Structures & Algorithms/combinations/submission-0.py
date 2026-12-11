class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        # input: 2 ints
        # output: every combination of k numbers chosen from range 1-n
        # combinations and not permutations so no duplicates with different order

        # brute force way is nested loop of n inside k
        # this is O(n^k)

        # k is depth of combination arrays
        # assume k = 2

        result = []
        

        def recursive(start, array):
            if len(array) == k:
                result.append(array.copy())
                return
            for i in range(start, n + 1):
                array.append(i)
                recursive(i + 1, array)
                array.pop()

        recursive(1, [])
        return result