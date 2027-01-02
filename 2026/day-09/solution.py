from pathlib import Path

import aoc_utils

year = 2026
day = 9

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

puzzle_input = input_path.read_text(encoding="utf-8").splitlines()

rows = len(puzzle_input)
cols = len(puzzle_input[0])


def up_value(row, col):
    row -= 1
    if row < 0 or row >= rows:
        return None
    else:
        value = puzzle_input[row][col]
        return value


def down_value(row, col):
    row += 1
    if row < 0 or row >= rows:
        return None
    else:
        value = puzzle_input[row][col]
        return value


def left_value(row, col):
    col -= 1
    if col < 0 or col >= cols:
        return None
    else:
        value = puzzle_input[row][col]
        return value


def right_value(row, col):
    col += 1
    if col < 0 or col >= cols:
        return None
    else:
        value = puzzle_input[row][col]
        return value


def evaluate(row, col):
    value = puzzle_input[row][col]
    up = up_value(row, col)
    down = down_value(row, col)
    left = left_value(row, col)
    right = right_value(row, col)

    candidates = {"|", "-", "F", "7", "L", "J"}
    if up in {"#", "-", "L", "J"} or up is None:
        candidates = candidates.intersection({"-", "F", "7"})
    elif up in {"|", "7", "F"}:
        candidates = candidates.intersection({"|", "L", "J"})
    if down in {"#", "-", "F", "7"} or down is None:
        candidates = candidates.intersection({"-", "L", "J"})
    elif down in {"|", "L", "J"}:
        candidates = candidates.intersection({"|", "F", "7"})
    if left in {"#", "|", "7", "J"} or left is None:
        candidates = candidates.intersection({"|", "F", "L"})
    elif left in {"-", "L", "F"}:
        candidates = candidates.intersection({"-", "7", "J"})
    if right in {"#", "|", "F", "L"} or right is None:
        candidates = candidates.intersection({"|", "7", "J"})
    elif right in {"-", "J", "7"}:
        candidates = candidates.intersection({"-", "F", "L"})

    if len(candidates) == 1:
        return candidates.pop()
    return "."


while True:
    found = False
    for row_index, row in enumerate(puzzle_input):
        for col_index, elem in enumerate(row):
            if elem == ".":
                computed_value = evaluate(row_index, col_index)
                if computed_value != ".":
                    puzzle_input[row_index] = (
                        puzzle_input[row_index][:col_index]
                        + computed_value
                        + puzzle_input[row_index][col_index + 1 :]
                    )
                    found = True
                    print(computed_value, row_index, col_index)
    if not found:
        break


print_times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def get_print_time():
    total_time = 0
    for row_index, row in enumerate(puzzle_input):
        for col_index, elem in enumerate(row):
            if elem in print_times:
                total_time += print_times[elem] * (1 + row_index + 1000 * col_index)

    return total_time


print(get_print_time())
print(puzzle_input)


class UnionFind:
    def __init__(self, n):
        # Everyone starts as their own boss, in a team of size 1
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        # 1. Walk up to find the top boss (no recursion, so no stack limit crashes)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]

        # 2. Point everyone on that path straight to the top boss (path compression)
        while self.parent[x] != root:
            next_person = self.parent[x]
            self.parent[x] = root
            x = next_person

        return root

    def union(self, a, b):
        boss_a = self.find(a)
        boss_b = self.find(b)

        if boss_a == boss_b:
            return False  # Already on the same team

        # Always attach the smaller team under the bigger team
        if self.size[boss_a] < self.size[boss_b]:
            boss_a, boss_b = boss_b, boss_a

        self.parent[boss_b] = boss_a
        self.size[boss_a] += self.size[boss_b]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)
