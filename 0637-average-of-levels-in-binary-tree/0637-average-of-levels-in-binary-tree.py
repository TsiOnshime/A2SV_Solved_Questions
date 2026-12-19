# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        res = []

        queue = deque()
        queue.append(root)

        while queue:
            n = len(queue)
            elems = 0
            for _ in range(n):
                node = queue.popleft()
                for neigh in [node.left, node.right]:
                    if neigh:
                        queue.append(neigh)
                elems += node.val
            
            res.append(elems/n)

        return res



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna