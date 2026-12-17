"""Decompose a positive integer into its unique sum of non-consecutive Fibonacci numbers.

Paper: https://www.olympiad.org.uk/papers/2023/bio/bio23-exam.pdf
Approach: Generate Fibonacci numbers up to n and recursively pick non-adjacent terms from largest down.
Complexity: O(log n) Fibonacci terms; greedy/backtracking search finds the unique representation in O(log^2 n).
Input: Single integer n (1 <= n <= 1,000,000).
Output: Space-separated Fibonacci numbers in descending order summing to n.
"""


def fib_gen(limit: int) -> list[int]:
    fib = [1, 2]
    while fib[-1] < limit:
        fib.append(fib[-1] + fib[-2])
    return fib


def find_largest(n: int, seq: list[int]) -> list[int]:
    largest = -1
    for i, val in enumerate(seq):
        if val <= n:
            largest = i
        else:
            break
    return seq[: largest + 1]


def solve(n: int) -> list[int]:
    fib = fib_gen(n)
    results: list[int] = []

    def backtrack(x: int, seq: list[int]) -> bool:
        if x in seq:
            results.append(x)
            return True
        if sum(seq) < x:
            return False
        for i in range(len(seq) - 1, -1, -1):
            # Enforce non-consecutive Fibonacci terms by slicing up to i - 2
            allowed = find_largest(x - seq[i], seq[: max(0, i - 1)])
            if backtrack(x - seq[i], allowed):
                results.append(seq[i])
                return True
        return False

    backtrack(n, find_largest(n, fib))
    return sorted(results, reverse=True)


if __name__ == "__main__":
    print(" ".join(map(str, solve(int(input().strip())))))
