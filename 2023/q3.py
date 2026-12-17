"""Find the minimum number of single-ball moves between four pegs to reach a target configuration.

Paper: https://www.olympiad.org.uk/papers/2023/bio/bio23-exam.pdf
Approach: Breadth-first search over 4-peg tuple states.
Complexity: O(V * 12) time and O(V) space, where V is the number of reachable peg states.
Input: Two lines of four space-separated strings (initial and target pegs; '0' denotes an empty peg).
Output: Single integer giving the minimum number of moves.
"""

from collections import deque


def parse_pegs(line: str) -> tuple[tuple[str, ...], ...]:
    pegs = []
    for peg in line.split():
        if peg == "0":
            pegs.append(())
        else:
            pegs.append(tuple(peg))
    return tuple(pegs)


def move(x: int, y: int, board: tuple[tuple[str, ...], ...]):
    if x == y or not board[x]:
        return None
    new_board = list(board)
    ball = board[x][-1]
    new_board[x] = board[x][:-1]
    new_board[y] = board[y] + (ball,)
    return tuple(new_board)


def solve(initial_line: str, target_line: str) -> int:
    initial = parse_pegs(initial_line)
    target = parse_pegs(target_line)
    if initial == target:
        return 0

    to_visit = deque([(initial, 0)])
    visited = {initial}

    while to_visit:
        curr, steps = to_visit.popleft()
        for x in range(4):
            if not curr[x]:
                continue
            for y in range(4):
                if x == y:
                    continue
                new_board = move(x, y, curr)
                if new_board is None or new_board in visited:
                    continue
                if new_board == target:
                    return steps + 1
                visited.add(new_board)
                to_visit.append((new_board, steps + 1))

    raise ValueError("Target configuration is unreachable")


if __name__ == "__main__":
    line1 = input()
    line2 = input()
    print(solve(line1, line2))
