from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # first instinct is to sort it to make in consecutive
        # if there are duplicates then put it into a seperate group
        # early check is to make sure the len is divisible by groupsize

        if len(hand) % groupSize != 0:
            return False

        hand.sort()

        count = Counter(hand)

        for i in range(0, len(hand)):
            # make group of nums[i] -> nums[i + groupSize - 1]
            if count[hand[i]] > 0:

                for k in range(0, groupSize):
                    card = hand[i] + k
                    if count[card] <= 0:
                        return False
                    count[card] -= 1

        return True
        
            
            
            
        


