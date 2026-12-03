class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:

        # it is true if the target = max a, max b and max c because you can combine in any order and get this without risk of overshooting

        # if nothing from a, b, c equals the target its false for sure

        # because numbers only go up, we can never use anything with a number higher than target



        # skip ones that are unusable, and combine all the rest

        a, b, c = 0, 0, 0
        for i in range(len(triplets)):
            if triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                triplets[i] = [0, 0, 0]
            a = max(a, triplets[i][0])
            b = max(b, triplets[i][1])
            c = max(c, triplets[i][2])
        
        if target == [a, b, c]:
            return True
        else:
            return False
        
        