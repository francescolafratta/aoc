from collections import Counter
from pathlib import Path

import aoc_utils

year = 2026
day = 2

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

COLOR_ORDER = "roygbv"
COLOR_INDEX = {color: index for index, color in enumerate(COLOR_ORDER)}


def dist(start: str, end: str) -> int:
    steps = (COLOR_INDEX[end] - COLOR_INDEX[start]) % len(COLOR_ORDER)
    return steps or len(COLOR_ORDER)


def part_one(puzzle_input: str) -> int:
    position = "r"
    distance = 0
    for char in puzzle_input:
        distance += dist(position, char)
        position = char
    return distance


def part_two(puzzle_input: str) -> int:
    counter = Counter(puzzle_input)
    position = "r"
    distance = 0
    while counter:
        key, max_distance = max(
            ((k, dist(position, k)) for k in counter),
            key=lambda item: item[1],
        )
        distance += max_distance
        position = key
        counter[key] -= 1
        if counter[key] == 0:
            del counter[key]
    return distance


if __name__ == "__main__":
    puzzle_input = input_path.read_text(encoding="utf-8").strip()
    print(part_one(puzzle_input))
    print(part_two(puzzle_input))
