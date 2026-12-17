/*
 * Simulate an explorer moving on an infinite grid while avoiding a fading trail.
 *
 * Paper: https://www.olympiad.org.uk/papers/2019/bio/bio19-exam.pdf
 * Approach: Track the last-visited move timestamp per grid coordinate in an ordered map;
 *           a cell is clear if unvisited or if (current_step - last_step >= t).
 * Complexity: O(m log m) time, O(min(m, t)) active cells (O(m) map entries), for m <= 10000.
 * Input: Single line with t (trail fade moves), instructions (L/R/F string), m (moves).
 * Output: Final explorer coordinates formatted as (x,y).
 *
 * Usage:
 *   ./q2            (Part A: reads from stdin)
 *   ./q2 --part b   (Part B: trace positions and facing after '8 FL 16')
 *   ./q2 --part c   (Part C: moves to cover [-10, 10]^2 with L and permanent trail)
 */

#include <iostream>
#include <map>
#include <string>
#include <utility>

using namespace std;

namespace Question2 {

pair<int, int> pair_sum(const pair<int, int> &a, const pair<int, int> &b) {
  return make_pair(a.first + b.first, a.second + b.second);
}

void PartA() {
  map<pair<int, int>, int> trail;
  pair<int, int> position(0, 0);
  int orientation = 0;
  pair<int, int> directions[] = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};

  int t, m;
  string instructions;
  if (!(cin >> t >> instructions >> m)) {
    return;
  }

  for (int i = 0; i < m; i++) {
    trail[position] = i;
    switch (instructions[i % instructions.length()]) {
    case 'L':
      orientation = (orientation + 3) % 4;
      break;
    case 'R':
      orientation = (orientation + 1) % 4;
      break;
    }

    bool possible_move = false;
    for (int j = 0; j < 4; j++) {
      pair<int, int> next_pos = pair_sum(position, directions[orientation]);
      auto it = trail.find(next_pos);
      if (it == trail.end() || i - it->second >= t) {
        possible_move = true;
        break;
      }
      orientation = (orientation + 1) % 4;
    }
    if (!possible_move) {
      break;
    }
    position = pair_sum(position, directions[orientation]);
  }

  cout << "(" << position.first << "," << position.second << ")
";
}

void PartB() {
  map<pair<int, int>, int> trail;
  pair<int, int> position(0, 0);
  int orientation = 0;
  pair<int, int> directions[] = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
  int t = 8;
  string instructions = "FL";
  int m = 16;

  for (int i = 0; i < m; i++) {
    cout << "(" << position.first << "," << position.second << ")
";
    trail[position] = i;
    switch (instructions[i % instructions.length()]) {
    case 'L':
      orientation = (orientation + 3) % 4;
      break;
    case 'R':
      orientation = (orientation + 1) % 4;
      break;
    }

    bool possible_move = false;
    for (int j = 0; j < 4; j++) {
      pair<int, int> next_pos = pair_sum(position, directions[orientation]);
      auto it = trail.find(next_pos);
      if (it == trail.end() || i - it->second >= t) {
        possible_move = true;
        break;
      }
      orientation = (orientation + 1) % 4;
    }
    if (!possible_move) {
      break;
    }
    position = pair_sum(position, directions[orientation]);
  }
  cout << "(" << position.first << "," << position.second << ")
";

  const char *compass = "NESW";
  cout << compass[orientation] << "
";
}

void PartC() {
  /*
  9  8  7  6
  10 1  0  5
  11 2  3  4
  12 13 14 15

  Spiral pattern covers every cell in [-10, 10] x [-10, 10] in one pass.
  */
  cout << 21 * 21 - 1 << "
";
}

} // namespace Question2

int main(int argc, char *argv[]) {
  ios_base::sync_with_stdio(false);
  cin.tie(NULL);

  if (argc == 3 && string(argv[1]) == "--part") {
    string part = argv[2];
    if (part == "b") {
      Question2::PartB();
      return 0;
    }
    if (part == "c") {
      Question2::PartC();
      return 0;
    }
  }

  Question2::PartA();
  return 0;
}
