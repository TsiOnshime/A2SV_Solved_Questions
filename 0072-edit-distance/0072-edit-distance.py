class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        rows = len(word1)
        cols = len(word2)

        distance = [[0] * (cols + 1) for _ in range(rows + 1)]

        for i in range(rows):
            distance[i][cols] = rows - i
        for i in range(cols):
            distance[rows][i] = cols - i
        

        for i in range(rows - 1, -1, -1):
            for j in range(cols - 1, -1, -1):
                if word1[i] == word2[j]:
                    distance[i][j] = distance[i + 1][j + 1]
                else:
                    # insert
                    insert = 1 + distance[i][j + 1]
                    # delete
                    delete = 1 + distance[i + 1][j]
                    # replace
                    replace = 1 + distance[i + 1][j + 1]

                    dist = min(insert, replace, delete)

                    distance[i][j] = dist

        return distance[0][0]
             


        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna