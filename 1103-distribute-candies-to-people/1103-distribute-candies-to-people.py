class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> list[int]:
        _sum = 0
        res = [0] * num_people
        # candies = 7, num_people = 4
        # j = 1, i = 0
        j = 1
        i = 0
        while candies:
            if j <= candies:
                res[i % num_people] += j
                candies -= j
                j += 1
                i += 1

            else:
                res[i % num_people] += candies
                break
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna