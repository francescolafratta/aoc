from pathlib import Path
from typing import TYPE_CHECKING

import aoc_utils

if TYPE_CHECKING:
    from sympy.core.relational import Equality

year = 2026
day = 7

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
INPUT_PATH = DAY_DIR / "input.txt"

Coordinate = tuple[int, int]


def parse_equations(lines: list[str]) -> list["Equality"]:
    """Translate each position rule into two linear SymPy equations."""
    from sympy import Eq, symbols

    equations = []
    for line in lines:
        line = line.strip()
        if not line:
            continue

        if " is at " in line:
            target, position = line.split(" is at ", 1)
            x, y = map(int, position.split(","))
            target_x, target_y = symbols(f"x_{target} y_{target}")
            equations.extend((Eq(target_x, x), Eq(target_y, y)))
        elif " is between " in line:
            target, references = line.split(" is between ", 1)
            first, second = references.split(" and ", 1)
            target_x, target_y = symbols(f"x_{target} y_{target}")
            first_x, first_y = symbols(f"x_{first} y_{first}")
            second_x, second_y = symbols(f"x_{second} y_{second}")
            equations.extend(
                (
                    Eq(2 * target_x, first_x + second_x),
                    Eq(2 * target_y, first_y + second_y),
                )
            )
        elif " is " in line and " from " in line:
            target, statement = line.split(" is ", 1)
            offset, source = statement.split(" from ", 1)
            dx, dy = map(int, offset.split(","))
            target_x, target_y = symbols(f"x_{target} y_{target}")
            source_x, source_y = symbols(f"x_{source} y_{source}")
            equations.extend(
                (
                    Eq(target_x, source_x + dx),
                    Eq(target_y, source_y + dy),
                )
            )
        else:
            raise ValueError(f"Unrecognized equation: {line!r}")

    return equations


def solve_targets(
    equations: list["Equality"], targets: tuple[str, ...]
) -> dict[str, Coordinate]:
    """Solve the system and return integer coordinates for the requested points."""
    from sympy import linsolve, symbols

    variables = sorted(
        {symbol for equation in equations for symbol in equation.free_symbols},
        key=str,
    )
    solutions = linsolve(equations, *variables)
    if len(solutions) != 1:
        raise ValueError(f"Expected one solution, found {solutions}")

    values = dict(zip(variables, next(iter(solutions)), strict=True))
    points = {}
    for target in targets:
        x = values[symbols(f"x_{target}")]
        y = values[symbols(f"y_{target}")]
        if x.is_Integer is not True or y.is_Integer is not True:
            raise ValueError(f"Could not determine integer coordinates for {target}")
        points[target] = (int(x), int(y))

    return points


def main() -> None:
    lines = INPUT_PATH.read_text(encoding="utf-8").splitlines()
    equations = parse_equations(lines)
    points = solve_targets(equations, ("SHOVEL", "X"))

    print(f"Part 1 (SHOVEL): {points['SHOVEL']}")
    print(f"Part 2 (X): {points['X']}")


if __name__ == "__main__":
    main()
