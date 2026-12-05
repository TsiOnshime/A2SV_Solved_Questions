# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        first = []
        second = []

        def get_leaves(root, fst):
            nonlocal first, second
            if not root:
                return 
            if not root.left and not root.right:
                if fst:
                    first.append(root.val)
                else:
                    second.append(root.val)
                return 
            get_leaves(root.left, fst)
            get_leaves(root.right, fst)

        get_leaves(root1, True)
        get_leaves(root2, False)

        return first == second

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna