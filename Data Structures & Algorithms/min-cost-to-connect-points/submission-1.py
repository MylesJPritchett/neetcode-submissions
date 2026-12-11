import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # manhattan distance = no diagonals

        # input: list of points (x,y)
        # output: total manhattan distance to connect all points

        # edge cases: 
        # 1 point = 0
        # 2 points = smallest between them
        # 3 points = min( min(a-b, b-c), min(a-c, b-c), min(a-b, a-c))
        # it grows exponentially because you need to find which order to go in as well as the distance between them

        # one idea is to build a 2d array of from and to with value being distance
        # then find minimum where points are used a minimum of once and maximum of twice

        # building array = O(n^2)
        # finding combinations = O(n^2)

        # optimisation that I can think of:
        # chunk nearby points
        # closest points connect first this is true!
        # furthest points connect first -> not neccesarily true (circle)

        # maybe a min heap for each points closest points
        # draw a line between the closest ones
        
        # if a point gets connected, remove it from all the heaps
        # this still seems expensive. still need to find all the points for each point and their distances


        n = len(points)
        visited = set()
        heap = [(0, 0)] # cost to reach point, point index
        total = 0

        while len(visited) < n:
            cost, i = heapq.heappop(heap)
            if i in visited:
                continue # already reached i before more cheaply
            visited.add(i)
            total += cost

            xi, yi = points[i]
            for j in range(n):
                if j not in visited:
                    xj, yj = points[j]
                    dist = abs(xi-xj) + abs(yi-yj)
                    heapq.heappush(heap, (dist,j ))

        return total
