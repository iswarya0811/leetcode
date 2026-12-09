class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        maxlen = 0
        left = 0
        cost = 0
        for right in range(len(t)):
            cost += abs(ord(s[right])-ord(t[right]))
            while cost > maxCost:
                cost -= abs(ord(s[left])-ord(t[left]))
                left += 1
            maxlen = max(right-left+1,maxlen)
        return maxlen
                
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna