from pathlib import Path

import aoc_utils

year = 2026
day = 4

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"


def has_loop_length(text: str, length: int) -> bool:
    chars_by_remainder: dict[int, str] = {}
    for position, char in enumerate(text):
        if char == "?":
            continue

        remainder = position % length
        previous_char = chars_by_remainder.get(remainder)
        if previous_char is not None and previous_char != char:
            return False
        chars_by_remainder[remainder] = char

    return True


def loop_length(text: str) -> int:
    for length in range(1, len(text) + 1):
        if has_loop_length(text, length):
            return length
    return len(text)


def part_one(puzzle_input: list[str]) -> int:
    return sum(loop_length(line) for line in puzzle_input)


def part_two(puzzle_input: list[str]) -> int:
    return loop_length("".join(puzzle_input))


if __name__ == "__main__":
    puzzle_input = input_path.read_text(encoding="utf-8").splitlines()
    print(part_one(puzzle_input))
    print(part_two(puzzle_input))
