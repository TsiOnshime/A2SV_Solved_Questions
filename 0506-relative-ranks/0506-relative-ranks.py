class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        n = len(score)
        res = [0] * n

        sorted_score = sorted(score, reverse=True)
        print(sorted_score)
        athlete_rank = {key: str(i + 1) for i, key in enumerate(sorted_score)}
        print(athlete_rank)

        for i in range(n):
            if athlete_rank[score[i]] == "1":
                res[i] = "Gold Medal"
            elif athlete_rank[score[i]] == "2":
                res[i] = "Silver Medal"
            elif athlete_rank[score[i]] == "3":
                res[i] = "Bronze Medal"
            else:
                res[i] = athlete_rank[score[i]]
        return res
            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna