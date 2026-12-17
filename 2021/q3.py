"""Find the minimum number of add, swap, and rotate operations to reach a target box ordering.

Paper: https://www.olympiad.org.uk/papers/2021/bio/bio21-exam.pdf
Approach: Breadth-first search over prefix permutations using a deque and visited set.
Complexity: O(sum_{k=1}^{b} k!) states (at most ~46,233 for b <= 8); O(b * sum k!) time and space.
Input: Single string of b (1 <= b <= 8) uppercase letters forming a permutation of the first b letters.
Output: Single integer giving the minimum number of operations.
"""

from collections import deque


def add(order: tuple[int, ...]) -> tuple[int, ...]:
    return order + (len(order),)


def swap(order: tuple[int, ...]) -> tuple[int, ...]:
    return (order[1], order[0]) + order[2:]


def rotate(order: tuple[int, ...]) -> tuple[int, ...]:
    return order[1:] + (order[0],)


def solve(target_str: str) -> int:
    target = tuple(ord(x) - ord("A") for x in target_str.strip())
    start = (0,)
    if start == target:
        return 1

    visited = {start}
    to_visit = deque([(start, 1)])

    while to_visit:
        curr, steps = to_visit.popleft()

        candidates = []
        if len(curr) < len(target):
            candidates.append(add(curr))
        if len(curr) >= 2:
            candidates.append(swap(curr))
            candidates.append(rotate(curr))

        for nxt in candidates:
            if nxt == target:
                return steps + 1
            if nxt not in visited:
                visited.add(nxt)
                to_visit.append((nxt, steps + 1))

    raise ValueError("Target permutation is unreachable")


if __name__ == "__main__":
    print(solve(input()))
