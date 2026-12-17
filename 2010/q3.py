"""Find the minimum number of fill, empty, and pour moves to measure a target volume with jugs.

Paper: https://www.olympiad.org.uk/papers/2010/bio/bio-10-exam.pdf
Approach: Breadth-first search over reachable jug-volume tuples.
Complexity: O(V * j^2) time and O(V) space, where V is the number of reachable states and j <= 3.
Input: Line 1: j target; Line 2: j space-separated jug capacities.
Output: Single integer giving the minimum number of steps.
"""

from collections import deque


def solve(capacities: list[int], target: int) -> int:
    n_jugs = len(capacities)
    start = (0,) * n_jugs
    if target == 0:
        return 0

    to_visit = deque([(start, 0)])
    visited = {start}

    while to_visit:
        curr_jugs, curr_steps = to_visit.popleft()

        if target in curr_jugs:
            return curr_steps

        next_states = []

        # OPTION 1: Fill
        for i in range(n_jugs):
            if curr_jugs[i] < capacities[i]:
                temp = list(curr_jugs)
                temp[i] = capacities[i]
                next_states.append(tuple(temp))

        # OPTION 2: Pour
        for i in range(n_jugs):
            if curr_jugs[i] == 0:
                continue
            for j in range(n_jugs):
                if i == j:
                    continue
                deficit = capacities[j] - curr_jugs[j]
                if deficit == 0:
                    continue
                amount_poured = min(deficit, curr_jugs[i])
                temp = list(curr_jugs)
                temp[i] -= amount_poured
                temp[j] += amount_poured
                next_states.append(tuple(temp))

        # OPTION 3: Empty
        for i in range(n_jugs):
            if curr_jugs[i] != 0:
                temp = list(curr_jugs)
                temp[i] = 0
                next_states.append(tuple(temp))

        for nxt in next_states:
            if nxt not in visited:
                visited.add(nxt)
                to_visit.append((nxt, curr_steps + 1))

    raise ValueError("Target volume is unreachable")


if __name__ == "__main__":
    _, target_val = [int(x) for x in input().split()]
    caps = [int(x) for x in input().split()]
    print(solve(caps, target_val))
