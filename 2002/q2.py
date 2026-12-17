"""Simulate break, in-riffle, and out-riffle card shuffles with nested repeats.

Paper: https://www.olympiad.org.uk/papers/2002/bio/bio02-exam.pdf
Approach: Direct simulation of deck permutations with a recursive bracket parser.
Complexity: O(N * K) time, O(N) space, where N is deck size and K is total expanded shuffles.
Input: Single line containing a shuffle description (< 20 chars, repeat counts 2-9).
Output: Single line of 8 space-separated integers showing final card order.
"""


def b_(deck: list[int]) -> list[int]:
    return deck[1:] + [deck[0]]


def i_(deck: list[int]) -> list[int]:
    half = len(deck) // 2
    new_deck = []
    for i in range(len(deck)):
        if i % 2 == 1:
            new_deck.append(deck[i // 2])
        else:
            new_deck.append(deck[i // 2 + half])
    return new_deck


def o_(deck: list[int]) -> list[int]:
    half = len(deck) // 2
    new_deck = []
    for i in range(len(deck)):
        if i % 2 == 0:
            new_deck.append(deck[i // 2])
        else:
            new_deck.append(deck[i // 2 + half])
    return new_deck


SHUFFLES = {"b": b_, "i": i_, "o": o_}


def parse(shuffle: str, deck: list[int]) -> list[int]:
    bracket_count = 0
    for idx, elem in enumerate(shuffle):
        if elem == "(":
            bracket_count += 1
        elif elem == ")":
            bracket_count -= 1
        elif elem in SHUFFLES and bracket_count == 0:
            deck = SHUFFLES[elem](deck)
        elif elem.isdigit() and bracket_count == 0:
            if shuffle[idx + 1] == "(":
                open_brackets = 0
                bracket_idx = idx + 1
                while True:
                    if shuffle[bracket_idx] == "(":
                        open_brackets += 1
                    elif shuffle[bracket_idx] == ")":
                        open_brackets -= 1
                    bracket_idx += 1
                    if open_brackets == 0:
                        break
                sub = shuffle[idx + 2 : bracket_idx - 1]
                for _ in range(int(elem)):
                    deck = parse(sub, deck)
            elif int(elem) != 1:
                for _ in range(int(elem) - 1):
                    deck = SHUFFLES[shuffle[idx + 1]](deck)
    return deck


def solve(shuffle: str, deck_size: int = 8) -> list[int]:
    cleaned = shuffle.replace(" ", "").strip()
    return parse(cleaned, list(range(1, deck_size + 1)))


def part_b() -> list[int]:
    """Result of applying 'bio' to a 20-card deck."""
    return solve("bio", deck_size=20)


def part_c() -> dict[str, int]:
    """Order (cycle length) of i, o, and b on an 8-card deck."""
    initial = list(range(1, 9))
    counts = {}
    for move in ("i", "o", "b"):
        deck = initial[:]
        counter = 0
        while True:
            deck = parse(move, deck)
            counter += 1
            if deck == initial:
                counts[move] = counter
                break
    return counts


if __name__ == "__main__":
    print(" ".join(map(str, solve(input()))))