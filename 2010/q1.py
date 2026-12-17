"""Find single-digit multipliers (2-9) that produce a digit anagram of the input integer.

Paper: https://www.olympiad.org.uk/papers/2010/bio/bio-10-exam.pdf
Approach: Compare digit frequency histograms (Counter) for each multiple 2..9.
Complexity: O(d) time, O(d) space, where d <= 9 is the number of digits.
Input: Single integer between 1 and 123456789 inclusive.
Output: Space-separated list of valid multipliers in ascending order, or NO.
"""

from collections import Counter


def solve(num: int) -> str:
    num_counter = Counter(str(num))
    solutions = []
    for i in range(2, 10):
        if Counter(str(num * i)) == num_counter:
            solutions.append(str(i))
    return " ".join(solutions) if solutions else "NO"


if __name__ == "__main__":
    print(solve(int(input().strip())))
