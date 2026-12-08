from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        missing = len(t)
        left = 0
        ans = ""

        for right in range(len(s)):

            if need[s[right]] > 0:
                missing -= 1

            need[s[right]] -= 1

            while missing == 0:

                window = s[left:right + 1]

                if ans == "" or len(window) < len(ans):
                    ans = window

                need[s[left]] += 1

                if need[s[left]] > 0:
                    missing += 1

                left += 1

        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna