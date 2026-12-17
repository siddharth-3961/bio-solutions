"""Evaluate the i-th element of a nested list-combinator expression over E, O, and T.

Paper: https://www.olympiad.org.uk/papers/2024/bio/bio24-exam.pdf
Approach: Parse the expression into composed Python callables C(f, g)(x) = g(f(g(x))) and apply to i.
Complexity: O(|d|) parse time, O(3^|d|) worst-case evaluation calls; exact integer math via math.isqrt.
Input: Single line containing description d (<= 12 chars) and integer i (1 <= i <= 2^60).
Output: Single integer giving the i-th value in the resulting list.
"""

import math


def closest_triangular(x: int) -> int:
    """Largest n such that n(n+1)/2 <= x, exact for arbitrarily large integers."""
    return (math.isqrt(1 + 8 * x) - 1) // 2


def T(n: int) -> int:
    return closest_triangular(n - 1) + 1


def E(n: int) -> int:
    return 2 * n


def O(n: int) -> int:
    return 2 * n - 1


def C(f, g):
    return lambda x: g(f(g(x)))


FUNCS_DICT = {"E": E, "O": O, "T": T}


def solve(description: str, idx: int) -> int:
    expression = [FUNCS_DICT[ch] if ch in FUNCS_DICT else ch for ch in description]

    while "(" in expression:
        last_open_bracket = -1
        closed_bracket = -1
        for i, elem in enumerate(expression):
            if elem == "(":
                last_open_bracket = i
            elif elem == ")":
                closed_bracket = i
                break
        sub = expression[last_open_bracket + 1 : closed_bracket]
        combined = sub[0]
        for elem in sub[1:]:
            combined = C(combined, elem)
        expression[last_open_bracket : closed_bracket + 1] = [combined]

    combined = expression[0]
    for elem in expression[1:]:
        combined = C(combined, elem)

    return combined(idx)


def part_b() -> int:
    """Count occurrences of 2 in the first 50 elements of TT."""
    return sum(1 for i in range(1, 51) if solve("TT", i) == 2)


if __name__ == "__main__":
    desc, idx_str = input().split()
    print(solve(desc, int(idx_str)))
