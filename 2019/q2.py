"""Simulate an explorer moving on an infinite grid while avoiding a fading trail.

Paper: https://www.olympiad.org.uk/papers/2019/bio/bio19-exam.pdf
Approach: Direct grid simulation storing active trail cell ages in a dictionary.
Complexity: O(m * t) time, O(t) space, for t <= 100 and m <= 10000.
Input: Single line with t (trail fade moves), instructions (L/R/F string), m (moves).
Output: Final explorer coordinates formatted as (x,y).
"""


def solve(n: int, instructions: str, m: int) -> tuple[int, int]:
    dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    letter_to_direction = {"F": 0, "R": 1, "L": 3}

    loc = (0, 0)
    direction = 0
    move_num = 0
    trail = {(0, 0): 1}
    failed = False

    while move_num < m:
        for instruction in instructions:
            direction = (direction + letter_to_direction[instruction]) % 4

            moved = False
            for _ in range(4):
                nxt = (loc[0] + dirs[direction][0], loc[1] + dirs[direction][1])
                if nxt in trail:
                    direction = (direction + 1) % 4
                else:
                    moved = True
                    break

            if not moved:
                failed = True
                break

            trail[loc] = 0
            loc = (loc[0] + dirs[direction][0], loc[1] + dirs[direction][1])
            move_num += 1

            for key in list(trail.keys()):
                trail[key] += 1
                if trail[key] >= n:
                    trail.pop(key)

            if move_num >= m:
                break

        if failed:
            break

    return loc


if __name__ == "__main__":
    t_str, instr, m_str = input().split()
    x, y = solve(int(t_str), instr, int(m_str))
    print(f"({x},{y})")
