"""Convert a Lojban digit string into its decimal integer representation.

Paper: https://www.olympiad.org.uk/papers/2002/bio/bio02-exam.pdf
Approach: Fixed two-character dictionary lookup across the input string.
Complexity: O(n) time, O(n) space, where n is the length of the Lojban string.
Input: Single line containing a Lojban string representing a number <= 1,000,000.
Output: Single line containing the corresponding decimal integer.
"""

from string import ascii_lowercase as alphabet

digits = {
    "pa": "1",
    "re": "2",
    "ci": "3",
    "vo": "4",
    "mu": "5",
    "xa": "6",
    "ze": "7",
    "bi": "8",
    "so": "9",
    "no": "0",
}

lojban_digits = {v: k for k, v in digits.items()}


def lojban_to_decimal(lojban: str) -> str:
    decimal = ""
    for i in range(len(lojban) // 2):
        decimal += digits[lojban[i * 2 : i * 2 + 2]]
    return decimal


def decimal_to_lojban(decimal: str) -> str:
    lojban = ""
    for digit in decimal:
        lojban += lojban_digits[digit]
    return lojban


def solve(lojban: str) -> str:
    return lojban_to_decimal(lojban.strip())


def part_b() -> str:
    """Compute sovo + rexa in Lojban."""
    decimal_ans = int(lojban_to_decimal("sovo")) + int(lojban_to_decimal("rexa"))
    return decimal_to_lojban(str(decimal_ans))


def part_c() -> str:
    """Find a self-descriptive Lojban number (equals sum of letter positions)."""
    num_decimal = 0
    while True:
        num_lojban = decimal_to_lojban(str(num_decimal))
        digit_sum = sum(alphabet.index(char) + 1 for char in num_lojban)
        if num_decimal == digit_sum:
            return num_lojban
        num_decimal += 1


if __name__ == "__main__":
    print(solve(input()))