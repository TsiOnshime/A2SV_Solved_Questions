class Solution:
    def findSecondMinimumValue(self, root: TreeNode | None) -> int:
        _min = float('inf')

        def dfs(node):
            nonlocal _min

            if not node:
                return

            if node.val != root.val:
                _min = min(node.val, _min)

            dfs(node.left)
            dfs(node.right)

        dfs(root)

        return _min if _min != float('inf') else -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna