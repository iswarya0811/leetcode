import math
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        totsum =sum(nums)
        mini = float('inf')
        n = len(nums)
        prefixsum = 0
        for i in range(len(nums)):
            prefixsum += nums[i]
            avg1 = prefixsum//(i+1)
            avg2 = (totsum-prefixsum)//(n-i-1) if (n-i-1) > 0 else 0
            ans = abs(avg1-avg2)
            if ans<mini:
                mini = ans
                index = i

        return index
            
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna