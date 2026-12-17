/*
 * Find the smallest palindromic integer strictly greater than a given number (up to 20 digits).
 *
 * Paper: https://www.olympiad.org.uk/papers/2019/bio/bio19-exam.pdf
 * Approach: Mirror the left half of the digit string; if the result is not strictly greater
 *           than the input, increment the left half (handling all-9s separately) and mirror.
 * Complexity: O(d) time, O(d) space, where d <= 20 is the number of digits.
 * Input: Single positive integer of up to 20 digits.
 * Output: Smallest palindromic integer strictly greater than the input.
 *
 * Usage:
 *   ./q1            (Part A: reads from stdin)
 *   ./q1 --part b   (Part B: max gap between consecutive <=20-digit palindromes)
 *   ./q1 --part c   (Part C: count of integers in 1..99999 not a sum of two palindromes)
 */

#include <algorithm>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>

using namespace std;

namespace Question1 {

string mirror_half(const string &left, bool odd_length) {
  string right = left;
  if (odd_length) {
    right.pop_back();
  }
  reverse(right.begin(), right.end());
  return left + right;
}

string next_palindrome(const string &n_str) {
  bool all_nines = true;
  for (char c : n_str) {
    if (c != '9') {
      all_nines = false;
      break;
    }
  }
  if (all_nines) {
    return "1" + string(n_str.size() - 1, '0') + "1";
  }

  bool odd = (n_str.size() % 2 == 1);
  size_t half_len = (n_str.size() + 1) / 2;
  string left = n_str.substr(0, half_len);

  string candidate = mirror_half(left, odd);
  if (candidate > n_str) {
    return candidate;
  }

  long long left_val = stoll(left) + 1;
  return mirror_half(to_string(left_val), odd);
}

void PartA() {
  string n_str;
  if (cin >> n_str) {
    cout << next_palindrome(n_str) << "
";
  }
}

void PartB() {
  // 11111111122111111111 - 11111111111111111111 = 11000000000
  string a = "11111111122111111111";
  string b = "11111111111111111111";
  long long a1 = stoll(a.substr(0, 10));
  long long b1 = stoll(b.substr(0, 10));
  long long a2 = stoll(a.substr(10, 10));
  long long b2 = stoll(b.substr(10, 10));
  long long c = ((long long)1e10) * (a1 - b1) + (a2 - b2);
  cout << c << "
";
}

void PartC() {
  vector<int> palindromes;
  for (int i = 0; i <= 999; i++) {
    string i_str = to_string(i);
    string temp = i_str;
    reverse(temp.begin(), temp.end());
    if (i > 0 && i_str.size() != 3) {
      palindromes.push_back(stoi(i_str + temp));
    }
    palindromes.push_back(stoi(i_str + temp.substr(1)));
  }

  unordered_set<int> totals;
  for (size_t i = 0; i < palindromes.size(); i++) {
    for (size_t j = 0; j <= i; j++) {
      int sum = palindromes[i] + palindromes[j];
      if (sum >= 1 && sum <= 99999) {
        totals.insert(sum);
      }
    }
  }
  cout << 99999 - totals.size() << "
";
}

} // namespace Question1

int main(int argc, char *argv[]) {
  ios_base::sync_with_stdio(false);
  cin.tie(NULL);

  if (argc == 3 && string(argv[1]) == "--part") {
    string part = argv[2];
    if (part == "b") {
      Question1::PartB();
      return 0;
    }
    if (part == "c") {
      Question1::PartC();
      return 0;
    }
  }

  Question1::PartA();
  return 0;
}
