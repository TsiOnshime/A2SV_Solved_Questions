class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        overlapping = True
        if ay1 > by2 or by1 > ay2 or ax2 < bx1 or ax1 > bx2:
            overlapping = False

        area1 = abs(ax2 - ax1) * abs(ay2 - ay1)
        area2 = abs(bx2 - bx1) * abs(by2 - by1)

        if not overlapping:
            return area1 + area2
        
        cx1 = max(ax1, bx1)
        cx2 = min(ax2, bx2)
        cy1 = max(ay1, by1)
        cy2 = min(ay2, by2)

        area3 = abs(cx2 - cx1) * abs(cy2 - cy1)

        return area1 + area2 - area3

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna