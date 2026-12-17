"""Find the i-th digit in the concatenated sequence of integers starting at n.

Paper: https://www.olympiad.org.uk/papers/2024/bio/bio24-exam.pdf
Approach: Exact digit-count prefix function inverted via exponential doubling and binary search.
Complexity: O(log^2(n + i)) time, O(1) space; exact for n, i <= 2^59 using integer arithmetic.
Input: Single line with two integers n and i (1 <= n, i <= 2^59).
Output: Single digit at 1-based position i.
"""


def len_seq_upto(x: int) -> int:
    """Total number of digits in the concatenation of 1..x."""
    if x <= 0:
        return 0
    digits_in_x = len(str(x))
    total = 0
    for i in range(digits_in_x - 1):
        total += (10 ** (i + 1) - 10**i) * (i + 1)
    remainder = (x - 10 ** (digits_in_x - 1) + 1) * digits_in_x
    return total + remainder


def len_seq_between(a: int, b: int) -> int:
    """Total digits in the concatenation of (a+1)..b."""
    return len_seq_upto(b) - len_seq_upto(a)


def locate_index(x: int) -> int:
    """Smallest integer k such that len_seq_upto(k) >= x."""
    low, high = 1, 2
    while len_seq_upto(high) < x:
        low, high = high, high * 2

    while low < high:
        mid = (low + high) // 2
        if len_seq_upto(mid) < x:
            low = mid + 1
        else:
            high = mid
    return low


def solve(n: int, i: int) -> str:
    adjusted_i = i + len_seq_upto(n - 1)
    num_containing_i = locate_index(adjusted_i)
    offset = len_seq_upto(num_containing_i) - adjusted_i
    return str(num_containing_i)[-offset - 1]


def part_b() -> int:
    """Count occurrences of '5' in the first 101 digits starting from 1."""
    return "".join(str(i) for i in range(1, 100))[:101].count("5")


def part_c() -> tuple[tuple[int, int], tuple[int, int]]:
    """First positions of '11111' and '987654321' in the sequence starting at 1."""
    seq = "".join(str(i) for i in range(1, 500))
    pos_11111 = (seq.find("11111") + 1, seq.find("11111") + 5)
    # Smallest boundary forming 987654321 is 1|98765432 followed by 1|98765433
    pos_987654321 = (len_seq_upto(198765432) - 7, len_seq_upto(198765432) + 1)
    return pos_11111, pos_987654321


if __name__ == "__main__":
    n_val, i_val = [int(x) for x in input().split()]
    print(solve(n_val, i_val))
