class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res = []

        def isSelfDividing(num):
            n = num
            num = str(num)

            i = 0
            while i < len(num):
                if int(num[i]) == 0:
                    return False
                if n % int(num[i]) != 0:
                    return False
                i += 1
            return True


        while left <= right:
            if isSelfDividing(left):
                res.append(left)
            left += 1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna