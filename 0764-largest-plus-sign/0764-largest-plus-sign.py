class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: list[list[int]]) -> int:
        rows, cols = n, n
  
        mines = set(map(tuple, mines))

        left = [[0] * cols for _ in range(rows)]
        right = [[0] * cols for _ in range(rows)]
        up = [[0] * cols for _ in range(rows)]
        down = [[0] * cols for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if (r, c) in mines:
                    continue
                left[r][c] = left[r][c - 1] + 1 if c - 1 >= 0 else 1

        for r in range(rows):
            for c in range(cols - 1, -1, -1):
                if (r, c) in mines:
                    continue
                right[r][c] = right[r][c + 1] + 1 if c + 1 < cols else 1 
        
        for c in range(cols):
            for r in range(rows):
                if (r, c) in mines:
                    continue
                up[r][c] = up[r - 1][c] + 1 if r - 1 >= 0 else 1
        
        for c in range(cols):
            for r in range(rows - 1, -1, -1):
                if (r, c) in mines:
                    continue
                down[r][c] = down[r + 1][c] + 1 if r + 1 < rows else 1

        max_value = 0
        for r in range(rows):
            for c in range(cols):
                if (r, c) in mines:
                    continue
                max_value = max(max_value, min([up[r][c], down[r][c], left[r][c], right[r][c]]))

        return max_value

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna