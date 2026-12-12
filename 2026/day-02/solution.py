import math
from collections import Counter
from pathlib import Path

import aoc_utils

year = 2026
day = 2

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"


simple = "roygbv"


def dist(start, end):
    x = simple.find(start)
    y = simple.find(end)
    if y > x:
        return y - x
    else:
        return len(simple) - x + y


position = "r"
distance = 0
puzzle_input = input_path.read_text(encoding="utf-8").strip()
for char in puzzle_input:
    distance += dist(position, char)
    position = char
print(distance)

position = "r"
distance = 0

counter = Counter(puzzle_input)

while any(count != 0 for count in counter.values()):
    distances = {
        key: dist(position, key) for key, count in counter.items() if count > 0
    }
    key, max_distance = max(
        ((key, distance) for key, distance in distances.items()),
        key=lambda item: item[1],
    )
    distance += max_distance
    position = key
    counter.subtract({key: 1})
print(distance)
