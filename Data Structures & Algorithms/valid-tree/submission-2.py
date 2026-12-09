from collections import defaultdict

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # input: number of nodes, list of edges between nodes
        # output: true or false if it is a valid tree

        # valid tree means it starts at a node, and branches to other nodes, but can never loop or go backwards

        # one way to check for loops is the rabbit and tortoise where you move the rabbit pointer 2 places and the tortoise once and if they ever line up there is a loop

        # another way to think about this is each node can only have one parent
        # in eg 2: node 3 has parents of 2 and 1 so is invalid

        # an early return is if there are more than n-1 edges then it cant be a valid tree

        if len(edges) != n - 1:
            return False

        # key = node, value = array of children
        nodes = defaultdict(list)
        for a, b in edges:
            # undirected so add to both
            nodes[a].append(b)
            nodes[b].append(a)
        
        seen = set()

        def dfs(node, previous):

            if node in seen:
                return False
            seen.add(node)

            for neighbour in nodes[node]:
                if neighbour == previous:
                    continue
                if not dfs(neighbour, node):
                    return False
            return True
            

        
        return dfs(0, -1) and len(seen) == n