# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        # combining trees with dp

        # each node we have a choice to include, or skip

        # instead of having a linear skip then you can get the next one, this time its skip and you can get both of the connected ones below it

        # base cases:
        # dp[i] = max(value, left.value + right.value)
        # dp[i] = max(dp[i], (dp[left] + dp[right])
        # no children = value
        

        # dp[0] = 0, fake parent of root has no money.
        # build from leaves as that is the only things you know for sure

        # idea is for each node return the max value with including it, and without including it

        # with = value + without_r + without_l
        # without = max(with_r, without_r) + max(with_l, without_l)

        def dfs(node):
            if not node:
                return (0, 0)
        
            lw, lwo = dfs(node.left)
            rw, rwo = dfs(node.right)
            maxWith = node.val + lwo + rwo
            maxWithout = max(lw, lwo) + max(rw, rwo)

            return (maxWith, maxWithout)
        

        return max(dfs(root))

