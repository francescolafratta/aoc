import math
from collections import Counter
from pathlib import Path

import aoc_utils

year = 2026
day = 1

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

puzzle_input = [
    int(line) for line in input_path.read_text(encoding="utf-8").splitlines()
]

counter = Counter(puzzle_input).most_common()

three_most_common = [key for key, value in counter[:3]]
three_least_common = [key for key, value in counter[-3:]]

three_most_common_product = math.prod(three_most_common)
three_least_common_product = math.prod(three_least_common)

print(three_most_common_product)
print(three_least_common_product)
