class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        max_count = 0

        for i in range(len(sequence)):
            s = i
            j = 0
            count = 0
            while s < len(sequence) and j < len(word):
                if sequence[s] != word[j]:
                    break
                s += 1
                j += 1
                if j == len(word):
                    count += 1
                    j = 0
            max_count = max(max_count, count)
        return max_count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna