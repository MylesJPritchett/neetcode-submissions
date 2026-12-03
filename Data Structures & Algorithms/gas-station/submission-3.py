class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        # some rules: the running cost always has to be lower or equal to the running gas (the gas in car always has to be 0 or greater)
        # this also means the first one needs to have cost <= gas
        # if it is ever the case that cost > gas then this starting point dosent work, and if its like this for all then it fails

        # the best place to try and start is probably the one with the highest gas - cost

        if sum(cost) > sum(gas):
            return -1

        tank = 0
        start = 0

        for i in range(0, len(gas)):
            tank = tank + (gas[i] - cost[i])
            if tank < 0:
                start = i + 1
                tank = 0
        
        return start
                

       