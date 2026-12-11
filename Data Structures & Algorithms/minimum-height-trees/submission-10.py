from collections import defaultdict
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        # input: size of tree, and the edges of the tree
        # output: root nodes that lead to the smallest height tree

        # guaranTREES: it is actually a tree, edges are distinct

        # edge cases: 
        # linked list style where no branching -> minimum will be the middle(s)
        # everything connects to a single node: this node will be min
        
        # max height = n, min height = 0 (if n=1) or 1

        # for each root node we need to calculate the height of the tree

        # steps for implementation:
        # 1. build tree
        # 2. walk tree for each node and calculate the height for that start
        # 3. sort to get the list with the lowest height

        # where this brute force duplicates work
        # from each node it is always the same answer. for how far it is to the end of the tree
        # as long as you are "holding" it by its longest side
        # leaves (only 1 connection) can never be the shortest root

        # i can remove all the leaves, and then remove all the new leaves and repeat until there are no more leaves left or more exact all that is left is leaves with O or 1 connections

        result = []

        edgeCount = defaultdict(list)

        for a, b in edges:
            edgeCount[a].append(b)
            edgeCount[b].append(a)
        
        count = n
        removed = set()
        leaves = set()

        while count > 2:
            
            leaves.clear()    

            for i in range(n):
                
                if len(edgeCount[i]) == 1:
                    leaves.add(i)
            
            for leaf in leaves:
                otherNode = edgeCount[leaf].pop()
                edgeCount[otherNode].remove(leaf)
                count -= 1
                removed.add(leaf)
     
        for i in range(n):
            if i not in removed:
                result.append(i)
        
        return result

