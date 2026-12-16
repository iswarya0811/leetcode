# cook your dish here
import sys


def solve():
    # Read all input tokens at once for fast I/O
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    t = int(input_data[0])
    idx = 1

    results = []
    for _ in range(t):
        n = int(input_data[idx])
        idx += 1

        # Extract the N artist IDs for the current test case
        artists = list(map(int, input_data[idx : idx + n]))
        idx += n

        seen = {artists[0]}
        comebacks = 0

        for i in range(1, n):
            if artists[i] != artists[i - 1] and artists[i] in seen:
                comebacks += 1
            seen.add(artists[i])

        results.append(str(comebacks))

    print("\n".join(results))


if __name__ == "__main__":
    solve()


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna