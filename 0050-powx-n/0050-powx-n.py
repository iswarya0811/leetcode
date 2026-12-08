def solve(x,n):
    if n==0:
        return 1.0
    half = solve(x,n//2)
    ans = half*half
    if n%2!=0:
        ans = x*ans
    return ans
class Solution:
    def myPow(self, x: float, n: int) -> float:
        ans = solve(x,abs(n))
        if n<0:
            ans = 1/ans
        return ans
        

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna