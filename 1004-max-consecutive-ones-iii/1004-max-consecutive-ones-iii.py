class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        count = 0
        right,left = 0,0
        maxlen=0
        for right in range(len(nums)):
            
            if nums[right] == 0:
                count +=1
            while count > k:
                if nums[left] == 0:
                    count-=1
                left +=1
            length = right-left+1
            if length > maxlen:
                maxlen = length
        return maxlen

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna