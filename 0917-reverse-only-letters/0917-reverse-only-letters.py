class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        def is_letter(chr):
            if ord('a') <= ord(chr) <= ord('z'):
                return True
            if ord('A') <= ord(chr) <= ord('Z'):
                return True
            return False
        
        l = 0
        r = len(s) - 1
        s_list = list(s)
        print(s_list)

        while l <= r: 
            if not is_letter(s_list[l]):
                l += 1
                continue
            if not is_letter(s_list[r]):
                r -= 1
                continue
            s_list[l], s_list[r] = s_list[r], s_list[l]
            l += 1
            r -= 1
        return "".join(s_list)




# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna