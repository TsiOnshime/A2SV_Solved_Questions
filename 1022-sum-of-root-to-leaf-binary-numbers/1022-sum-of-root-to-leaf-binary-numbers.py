# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        def dfs(node, current):
            if not node:
                return 0

            value = (current << 1) | node.val

            if node.left == None and node.right == None:
                return value
            return dfs(node.left, value) + dfs(node.right, value)
        
        return dfs(root, 0)
        



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna