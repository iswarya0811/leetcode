# cook your dish here
from collections import Counter
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(t):
        n = int(input_data[idx])
        idx += 1
        
        badges = input_data[idx : idx + n]
        idx += n
        
        freq = Counter(badges)
        unique_count = sum(1 for count in freq.values() if count == 1)
        
        if unique_count <= 1:
            results.append(str(n))
        else:
            results.append(str(n - unique_count + 2))
            
    print('\n'.join(results))

if __name__ == '__main__':
    solve()


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna