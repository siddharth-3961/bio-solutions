"""Find the 1-based alphabetical rank of a word among all valid words with the same letter-value score.

Paper: https://www.olympiad.org.uk/papers/2024/bio/bio24-exam.pdf
Approach: Brute-force enumeration — DP over integer partitions (parts 1..26), filter multisets that
          can avoid adjacent duplicates, generate unique permutations, filter valid words, and sort.
Complexity: Exponential in score; works on small scores (e.g. <= 15) and does NOT meet the 1-second
            official BIO time limit for the full constraint (score <= 75, which requires counting DP).
Input: Single uppercase word with no adjacent identical letters (score <= 75 in the official spec).
Output: Single integer giving the 1-based alphabetical position of the word among valid same-score words.
"""

from collections import Counter


def get_score(w: str) -> int:
    return sum(ord(x) - 64 for x in w)


def possibly_no_adj(w: str) -> bool:
    """Quick filter: a multiset can avoid adjacent duplicates iff max frequency <= ceil(len / 2)."""
    letter_counts = Counter(w)
    return max(letter_counts.values()) <= (len(w) + 1) / 2


def find_partitions(n: int) -> set[str]:
    """All sorted letter multisets whose A=1..Z=26 values sum to n."""
    dp: list[set[str]] = [{""}]
    for i in range(1, n + 1):
        temp: set[str] = set()
        for j in range(1, min(i + 1, 27)):
            ch = chr(j + 64)
            for elem in dp[i - j]:
                temp.add("".join(sorted(elem + ch)))
        dp.append(temp)
    return dp[-1]


def no_adj(w: str) -> bool:
    for i in range(len(w) - 1):
        if w[i] == w[i + 1]:
            return False
    return True


def unique_permutations(word: str):
    """Yield all distinct permutations of word."""
    if len(word) <= 1:
        yield word
        return

    s = "".join(sorted(word))
    for i, char in enumerate(s):
        if i > 0 and char == s[i - 1]:
            continue
        rest = s[:i] + s[i + 1 :]
        for p in unique_permutations(rest):
            yield char + p


def all_valid_words(score: int) -> list[str]:
    words = [x for x in find_partitions(score) if possibly_no_adj(x)]
    valid: set[str] = set()
    for w in words:
        for anagram in unique_permutations(w):
            if no_adj(anagram):
                valid.add(anagram)
    return sorted(valid)


def solve(word: str) -> int:
    word = word.strip()
    words_with_anagrams = all_valid_words(get_score(word))
    return words_with_anagrams.index(word) + 1


def part_b() -> str:
    """Alphabetically first valid word with the same score as 'ACE'."""
    return all_valid_words(get_score("ACE"))[0]


if __name__ == "__main__":
    print(solve(input()))
