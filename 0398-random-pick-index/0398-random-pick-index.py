import random
from collections import defaultdict
class Solution:

    def __init__(self, nums: list[int]):
        self.num_indices = defaultdict(list)
        for i in range(len(nums)):
            self.num_indices[nums[i]].append(i)

    def pick(self, target: int) -> int:
        return random.choice(self.num_indices[target])
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna