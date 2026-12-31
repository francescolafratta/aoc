from dataclasses import dataclass, field
from pathlib import Path

import aoc_utils

year = 2026
day = 8


aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"
puzzle_input = input_path.read_text(encoding="utf-8").splitlines()
print(puzzle_input)
seed = puzzle_input[0].split("Seed: ")[1]
pw_start = int(puzzle_input[1].split("start: ")[1])
pw_length = int(puzzle_input[2].split("length: ")[1])
print(seed, pw_start, pw_length)


def find_length(n):
        return len(seed) + ((n)*(n+1)) // 2


def find_min_param(lo: int, hi: int, index) -> int | None:
    """Return smallest x in [lo, hi] where ok(x) is True, or None if none exists."""
    ans = None
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if find_length(mid) > index:
            ans = mid
            hi = mid - 1  # try to go lower
        else:
            lo = mid + 1  # need a higher value
    return ans



def char_at(index):
    if index >= 0 and index < len(seed):
        return seed[index]
    else:
        leng = find_min_param(1, 100000000, index)
        tot_leng = find_length(leng)
        new_index = tot_leng-index-1
        return char_at(leng - 1 + new_index)


nums = list(range(pw_start-1, pw_start-1 + pw_length))
pw = ""
for num in nums:
    pw += char_at(num)

print(pw)

nums = list(range(pw_start-1 + 100000000000000, pw_start-1 + 100000000000000 + pw_length))
pw = ""
for num in nums:
    pw += char_at(num)

print(pw)