# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def convertBST(self, root):
        total = 0

        def greaterBST(node):
            nonlocal total

            if not node:
                return

            # 1. Visit right subtree
            greaterBST(node.right)

            # 2. Add current node to running sum
            total += node.val
            node.val = total

            # 3. Visit left subtree
            greaterBST(node.left)

        greaterBST(root)
        return root

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna