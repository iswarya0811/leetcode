class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        leftsum,rightsum = 0,sum(nums)
        for i,num in enumerate(nums):
            rightsum -= num
            if leftsum == rightsum:
                return i
            leftsum += num
        
        return -1



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna