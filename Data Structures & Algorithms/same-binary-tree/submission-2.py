# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        p_nodes, q_nodes = [], []

        self.dfs(p, p_nodes)
        print(p_nodes)
        self.dfs(q, q_nodes)
        print(q_nodes)

        return p_nodes == q_nodes

    def dfs(self, node, nodes):
        if node:
            nodes.append(node.val)
            
        else:
            return
        if node.left:
            self.dfs(node.left, nodes)
        else:
            nodes.append(None)
        if node.right:
            self.dfs(node.right, nodes)
        else:
            nodes.append(None)

        