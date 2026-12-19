class Solution:
    def isToeplitzMatrix(self, matrix: list[list[int]]) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        def isToeplitz(r, c, val):
            while r < rows and c < cols:
                if matrix[r][c] == val:
                    r += 1
                    c += 1
                else:
                    return False
            return True
        
        for i in range(rows):
            if not isToeplitz(i, 0, matrix[i][0]):
                return False

        for i in range(cols):
            if not isToeplitz(0, i, matrix[0][i]):
                return False
        
        return True


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna