class Solution:
    def dayOfYear(self, date: str) -> int:
        year, month, day = date.split("-")
        day_count = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] 
        leap_day_count = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31] 

        def calcDay(day_count):
            for i in range(1, len(day_count)):
                day_count[i] += day_count[i - 1]
            
            _sum = day_count[int(month) - 1 - 1] if int(month) - 1 > 0 else 0

            _sum += int(day)

            return _sum

        if int(year) % 100 == 0 and int(year) % 400 == 0:
            return calcDay(leap_day_count)
        if int(year) % 100 != 0 and int(year) % 4 == 0:
            return calcDay(leap_day_count)
        return calcDay(day_count)
        


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna