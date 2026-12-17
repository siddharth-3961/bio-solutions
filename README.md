# bio-solutions

Selected solutions to **British Informatics Olympiad (BIO) Round One** problems in Python and C++, originally written while preparing for and sitting the olympiad and later tidied up for readability and reproducibility.

Exam PDFs are not committed; each solution links directly to the official BIO archive at [olympiad.org.uk/papers](https://www.olympiad.org.uk/papers/).

## Usage

**Run an individual Python solution** (reads the official Part (a) format from `stdin`):

```bash
echo "E(OE) 3" | python3 bio/2024/q2.py
# 350
```

**Build and run a C++ solution** (default runs Part (a); pass `--part b` or `--part c` for written-part helpers):

```bash
g++ -std=c++17 -O2 -o bio/2019/q2 bio/2019/q2.cpp
echo "8 FL 9" | ./bio/2019/q2
# (2,-1)
```

For problems with written-part helpers (2002 Q1–Q2, 2024 Q1–Q2), `part_b()` and `part_c()` are exposed as callable functions inside the corresponding file.

## Solution approaches

| Year | Question | Language | Approach | Complexity |
| :--- | :--- | :--- | :--- | :--- |
| 2002 | Q1: Lojban (a–c) | Python | Two-character lookup dictionary | $O(n)$ time, $O(n)$ space |
| 2002 | Q2: Shuffling (a–c) | Python | Direct deck simulation + recursive bracket parser | $O(N \cdot K)$ time, $O(N)$ space |
| 2002 | Q3: Mops (a) | Python | Bottom-up DP over additive splits and divisor pairs | $O(n^2)$ time, $O(n)$ space |
| 2010 | Q1: Anagram Numbers (a) | Python | Digit-frequency `Counter` comparison for multiples 2–9 | $O(d)$ time, $O(d)$ space |
| 2010 | Q3: Jugglery (a) | Python | BFS over jug-volume tuple states | $O(V \cdot j^2)$ time, $O(V)$ space |
| 2019 | Q1: Palindromic Numbers (a–c) | C++ | Left-half mirroring with conditional increment | $O(d)$ time, $O(d)$ space |
| 2019 | Q2: Trail (a–c) | C++ & Python | Grid simulation with timestamp map (C++) / aging dict (Py) | $O(m \log m)$ C++ / $O(m \cdot t)$ Py |
| 2021 | Q1: Down Pat (a) | Python | Memoized recursive split with alphabetical-order guard | $O(n \cdot 2^n)$ worst-case ($n \le 12$) |
| 2021 | Q3: Window Dressing (a) | Python | BFS over prefix permutations (`deque` + visited set) | $O(b \sum_{k=1}^b k!)$ ($b \le 8$) |
| 2023 | Q1: Zeckendorf Representation (a) | Python | Recursive non-consecutive Fibonacci decomposition | $O(\log^2 n)$ time, $O(\log n)$ space |
| 2023 | Q3: Dreaming Spires (a) | Python | BFS over 4-peg tuple states | $O(V)$ time and space |
| 2024 | Q1: Integer Strings (a–c) | Python | Digit-count prefix sum + doubling/binary search | $O(\log^2(n + i))$ time, $O(1)$ space |
| 2024 | Q2: Parsing Lists (a–b) | Python | Higher-order function combinators + exact `math.isqrt` | $O(\|d\|)$ parse, exact integer eval |
| 2024 | Q3: Word Game (a–b) | Python | Brute-force partition DP + unique permutation filter | Exponential in score (small inputs only; exceeds 1s limit for score $\le 75$) |