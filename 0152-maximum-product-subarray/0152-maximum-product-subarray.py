class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curMax, curMin = 1, 1
        maxProd = max(nums)

     

        for n in nums:
            if n == 0:
                curMin = 1
                curMax = 1
                continue
            tmp = curMax * n
            curMax = max(n * curMax, n * curMin, n)
            curMin = min(tmp, n * curMin, n)
            maxProd = max(maxProd, curMax)
        
        return maxProd

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna