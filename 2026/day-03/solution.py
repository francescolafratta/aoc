from collections import Counter
from itertools import combinations
from pathlib import Path

import aoc_utils

# The grid origin (0, 0) is the top-left corner.
# Here x represents the row and y represents the column.
year = 2026
day = 3

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"


class Point:
    def __init__(self, row: int, column: int):
        # x is the row, y is the column: Point(row, column) -> Point(x, y).
        self.row = row
        self.column = column

    def squared_distance_to(self, other: "Point") -> int:
        # Compute squared Euclidean distance without a square root.
        dx = self.column - other.column
        dy = self.row - other.row
        return dx * dx + dy * dy


class Square:
    def __init__(self, p1: Point, p2: Point, p3: Point, p4: Point):
        # Coordinates use (x, y), where x is the row and y is the column.
        self.points = [p1, p2, p3, p4]

    def is_square(self) -> bool:
        # A square has four equal sides and two equal diagonals.
        # For squared distances, the diagonal must be twice the side length.
        pairs = list(combinations(self.points, 2))
        distances = [p1.squared_distance_to(p2) for p1, p2 in pairs]
        distance_counts = Counter(distances)
        if len(distance_counts) != 2:
            return False

        side_squared, diagonal_squared = sorted(distance_counts)
        return (
            distance_counts[side_squared] == 4
            and distance_counts[diagonal_squared] == 2
            and diagonal_squared == 2 * side_squared
        )


def part_one(puzzle_input: list[str]) -> int:
    count = 0
    nrows = len(puzzle_input)
    for row_index, row in enumerate(puzzle_input):
        positions = [column for column, char in enumerate(row) if char == "#"]
        for start, end in combinations(positions, 2):
            bottom_row = row_index + end - start
            if (
                bottom_row < nrows
                and puzzle_input[bottom_row][start] == "#"
                and puzzle_input[bottom_row][end] == "#"
            ):
                count += 1
    return count


def find_points(puzzle_input: list[str]) -> list[Point]:
    return [
        Point(row, column)
        for row, line in enumerate(puzzle_input)
        for column, char in enumerate(line)
        if char == "#"
    ]


def in_bounds(point: Point, nrows: int, ncolumns: int) -> bool:
    return 0 <= point.row < nrows and 0 <= point.column < ncolumns


def part_two(puzzle_input: list[str]) -> int:
    nrows = len(puzzle_input)
    ncolumns = len(puzzle_input[0])
    points = find_points(puzzle_input)
    squares = set()

    for p1, p2 in combinations(points, 2):
        drow = p2.row - p1.row
        dcolumn = p2.column - p1.column

        for perpendicular_row, perpendicular_column in (
            (-dcolumn, drow),
            (dcolumn, -drow),
        ):
            candidate_points = (
                p1,
                p2,
                Point(p1.row + perpendicular_row, p1.column + perpendicular_column),
                Point(p2.row + perpendicular_row, p2.column + perpendicular_column),
            )

            if not all(in_bounds(point, nrows, ncolumns) for point in candidate_points):
                continue

            if not all(
                puzzle_input[point.row][point.column] == "#"
                for point in candidate_points
            ):
                continue

            if Square(*candidate_points).is_square():
                coordinates = {(point.row, point.column) for point in candidate_points}
                squares.add(tuple(sorted(coordinates)))

    return len(squares)


if __name__ == "__main__":
    puzzle_input = input_path.read_text(encoding="utf-8").splitlines()
    print(part_one(puzzle_input))
    print(part_two(puzzle_input))
