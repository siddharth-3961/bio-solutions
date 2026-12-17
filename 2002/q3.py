"""Find the minimum number of 1s needed to form n using only addition and multiplication.

Paper: https://www.olympiad.org.uk/papers/2002/bio/bio02-exam.pdf
Approach: Bottom-up dynamic programming over additive splits (j + (i-j)) and factor pairs (j * (i//j)).
Complexity: O(n^2) time, O(n) space (halved additive loop + sqrt divisor loop).
Input: Single integer n (1 <= n <= 10000).
Output: Single integer giving the shortest mop length for n.
"""

import math


def mops(n: int) -> list[int]:
    dp = [0, 1]
    for i in range(2, n + 1):
        best = i
        for j in range(1, i // 2 + 1):
            val = dp[j] + dp[i - j]
            if val < best:
                best = val
        for j in range(2, math.isqrt(i) + 1):
            if i % j == 0:
                val = dp[j] + dp[i // j]
                if val < best:
                    best = val
        dp.append(best)
    return dp


def solve(n: int) -> int:
    return mops(n)[n]


if __name__ == "__main__":
    print(solve(int(input().strip())))
