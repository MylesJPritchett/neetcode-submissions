class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        # it is true if the target = max a, max b and max c because you can combine in any order and get this without risk of overshooting

        # if nothing from a, b, c equals the target its false for sure

        # because numbers only go up, we can never use anything with a number higher than target



        # skip ones that are unusable, and combine all the rest

        a, b, c = 0, 0, 0
        for triplet in triplets:
            if triplet[0] > target[0] or triplet[1] > target[1] or triplet[2] > target[2]:
                continue
            a = max(a, triplet[0])
            b = max(b, triplet[1])
            c = max(c, triplet[2])
            if target == [a, b, c]:
                return True
        
        return target == [a, b, c]
        
        