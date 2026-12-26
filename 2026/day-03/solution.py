from collections import Counter
from itertools import combinations
from pathlib import Path

import aoc_utils

year = 2026
day = 3

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

puzzle_input = input_path.read_text(encoding="utf-8").splitlines()

count = 0
nrows = len(puzzle_input)
for index, row in enumerate(puzzle_input):
    positions = [i for i, char in enumerate(row) if char == "#"]
    pairs = list(combinations(positions, 2))
    for start, end in pairs:
        if end - start + index < nrows:
            if (
                puzzle_input[end - start + index][start] == "#"
                and puzzle_input[end - start + index][end] == "#"
            ):
                count += 1


print(count)


class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def squared_distance_to(self, other: "Point") -> int:
        dx = self.x - other.x
        dy = self.y - other.y
        return dx * dx + dy * dy


class Square:
    def __init__(self, p1: Point, p2: Point, p3: Point, p4: Point):
        self.points = [p1, p2, p3, p4]

    def is_square(self) -> bool:
        pairs = list(combinations(self.points, 2))
        distances = [p1.squared_distance_to(p2) for p1, p2 in pairs]
        distance_counts = Counter(distances)
        if len(distance_counts) != 2:
            return False

        side_square_length, diagonal_square_length = sorted(distance_counts.keys())
        return (
            distance_counts[side_square_length] == 4
            and distance_counts[diagonal_square_length] == 2
            and diagonal_square_length == 2 * side_square_length
        )


points = [
    Point(y, x)
    for y, row in enumerate(puzzle_input)
    for x, char in enumerate(row)
    if char == "#"
]

ncolumns = len(puzzle_input[0])
squares = set()

for p1, p2 in combinations(points, 2):
    dx = p2.x - p1.x
    dy = p2.y - p1.y

    for perpendicular_x, perpendicular_y in ((-dy, dx), (dy, -dx)):
        p3 = Point(p1.x + perpendicular_x, p1.y + perpendicular_y)
        p4 = Point(p2.x + perpendicular_x, p2.y + perpendicular_y)

        candidate_points = (p1, p2, p3, p4)
        coordinates = {(point.x, point.y) for point in candidate_points}

        if (
            all(
                0 <= point.x < nrows and 0 <= point.y < ncolumns
                for point in candidate_points
            )
            and all(puzzle_input[point.x][point.y] == "#" for point in candidate_points)
            and Square(*candidate_points).is_square()
        ):
            squares.add(tuple(sorted(coordinates)))

print(len(squares))
