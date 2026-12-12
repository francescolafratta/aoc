import math
from collections import Counter
from pathlib import Path

import aoc_utils

year = 2026
day = 1

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"


def part_one(counts: list[tuple[int, int]]) -> int:
    three_most_common = [key for key, _ in counts[:3]]
    return math.prod(three_most_common)


def part_two(counts: list[tuple[int, int]]) -> int:
    three_least_common = [key for key, _ in counts[-3:]]
    return math.prod(three_least_common)


if __name__ == "__main__":
    puzzle_input = [
        int(line) for line in input_path.read_text(encoding="utf-8").splitlines()
    ]
    counts = Counter(puzzle_input).most_common()
    print(part_one(counts))
    print(part_two(counts))
