
from collections import deque

class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:

        queue = deque([(0, 0)])
        visited = {(0, 0)}

        while queue:
            a, b = queue.popleft()

            # Check whether we have the target amount
            if a + b == target:
                return True

            # Generate all six possible operations
            states = [
                (x, b),  # Fill jug 1
                (a, y),  # Fill jug 2
                (0, b),  # Empty jug 1
                (a, 0),  # Empty jug 2
            ]

            # Pour jug 1 into jug 2
            amount = min(a, y - b)
            states.append((a - amount, b + amount))

            # Pour jug 2 into jug 1
            amount = min(b, x - a)
            states.append((a + amount, b - amount))

            for state in states:
                if state not in visited:
                    visited.add(state)
                    queue.append(state)

        return False


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna