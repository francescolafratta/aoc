from pathlib import Path
from typing import Callable

import aoc_utils

year = 2026
day = 8

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
INPUT_PATH = DAY_DIR / "input.txt"


def parse_input(lines: list[str]) -> tuple[str, int, int]:
    seed = lines[0].removeprefix("Seed: ")
    password_start = int(lines[1].removeprefix("Password start: "))
    password_length = int(lines[2].removeprefix("Password length: "))
    return seed, password_start, password_length


CharAt = Callable[[int], str]


def make_char_at(seed: str) -> CharAt:
    def expansion_length(level: int) -> int:
        return len(seed) + level * (level + 1) // 2

    def find_level(index: int) -> int:
        low = 1
        high = index
        result = 0

        while low <= high:
            mid = low + (high - low) // 2
            if expansion_length(mid) > index:
                result = mid
                high = mid - 1
            else:
                low = mid + 1

        return result

    def char_at(index: int) -> str:
        if index < 0:
            raise ValueError("Character index cannot be negative")

        while index >= len(seed):
            level = find_level(index)
            new_index = expansion_length(level) - index - 1
            index = level - 1 + new_index

        return seed[index]

    return char_at


def build_password(
    char_at: CharAt, password_start: int, password_length: int
) -> str:
    return "".join(
        char_at(index)
        for index in range(password_start - 1, password_start - 1 + password_length)
    )


def main() -> None:
    lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
    seed, password_start, password_length = parse_input(lines)
    char_at = make_char_at(seed)

    print(build_password(char_at, password_start, password_length))
    print(
        build_password(
            char_at,
            password_start + 100_000_000_000_000,
            password_length,
        )
    )


if __name__ == "__main__":
    main()