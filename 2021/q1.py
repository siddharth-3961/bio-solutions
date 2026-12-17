"""Determine whether two strings and their concatenation satisfy the recursive 'pat' property.

Paper: https://www.olympiad.org.uk/papers/2021/bio/bio21-exam.pdf
Approach: Recursive split check with alphabetical-ordering guard before recursing.
Complexity: O(n * 2^n) worst-case without memoization, fast for n <= 12 (cached via lru_cache).
Input: Single line containing two space-separated uppercase strings s1 and s2 (1..6 letters each).
Output: Three lines (YES or NO) for s1, s2, and s1+s2.
"""

from functools import lru_cache


@lru_cache(maxsize=None)
def pat(x: str) -> bool:
    if len(x) == 1:
        return True
    for i in range(1, len(x)):
        fst = x[:i]
        snd = x[i:]
        if max(snd) < min(fst) and pat(fst[::-1]) and pat(snd[::-1]):
            return True
    return False


def solve(s1: str, s2: str) -> list[str]:
    return ["YES" if pat(s) else "NO" for s in (s1, s2, s1 + s2)]


if __name__ == "__main__":
    s1_in, s2_in = input().split()
    for line in solve(s1_in, s2_in):
        print(line)
