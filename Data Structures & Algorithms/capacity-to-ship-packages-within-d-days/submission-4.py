class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
       
        
        startingCapacity = max(weights)

        def daysNeeded(capacity):
            currentDay = 0
            dailyLoad = 0
            for weight in weights:
                if dailyLoad + weight == capacity:
                    dailyLoad = 0
                    currentDay += 1
                elif dailyLoad + weight > capacity:
                    dailyLoad = weight
                    currentDay += 1
                else:
                    dailyLoad += weight

            if dailyLoad > 0:
                currentDay += 1
            
            return currentDay

        low, high = max(weights), sum(weights)

        while low < high:
            mid = (low + high) // 2
            daysRequired = daysNeeded(mid)
            if daysRequired > days:
                low = mid + 1
            elif daysRequired <= days:
                high = mid
            
        return low

