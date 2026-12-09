class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        left = 0
        maxlen = 0
        freq = {}
        for right in range(len(fruits)):
            if fruits[right] not in freq:
                freq[fruits[right]] = 1
            else:
                freq[fruits[right]] += 1
            while len(freq) > 2:
                freq[fruits[left]] -= 1
                if freq[fruits[left]] == 0:
                    del freq[fruits[left]]
                left += 1
            maxlen = max(maxlen,right-left+1)
        return maxlen
        
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna