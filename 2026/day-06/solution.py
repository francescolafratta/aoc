import math
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path

import aoc_utils

year = 2026
day = 6


aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

puzzle_input = input_path.read_text(encoding="utf-8").splitlines()


my_dict = defaultdict(list)


def bfs(graph: dict[str, list[str]], start: str) -> dict[str, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in graph.get(current, ()):
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


for elem in puzzle_input:
    first, secondlist = elem.split("-")
    secondlist = secondlist.split(",")
    for secondelem in secondlist:
        my_dict[first].append(secondelem)
        my_dict[secondelem].append(first)


vertices = [key for key, value in my_dict.items() if len(value) == 2]
print(vertices)

print("\n")
possible_centers = [key for key, value in my_dict.items() if len(value) == 4]

key_count = len(my_dict)
nrows = int(math.sqrt(key_count))
print(nrows)

print(bfs(my_dict, vertices[0])[vertices[1]])
print(bfs(my_dict, vertices[0])[vertices[2]])
print(bfs(my_dict, vertices[0])[vertices[3]])

# since vertex 0 has distance nrows -1 to vertex 2 and 3, it means vertex 0 and 1 are opposite

steps_from_center_to_vertices = nrows // 2

for candidate in possible_centers:
    distances = bfs(my_dict, candidate)
    d1, d2, d3, d4 = (
        distances[vertices[0]],
        distances[vertices[1]],
        distances[vertices[2]],
        distances[vertices[3]],
    )
    if d1 == d2 == d3 == d4:
        print(candidate)


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.

# (0,0 is center of the grid of course not of the square) where x increases as you move right, y increases as you move up


xmin, xmax = 20, 60
ymin, ymax = 20, 60

points = {
    (47, 30): "1",
    (29, 59): "2",
    (56, 35): "3",
}

for y in range(ymax, ymin - 1, -1):
    row = []
    for x in range(xmin, xmax + 1):
        if (x, y) in points:
            cell = f" {points[(x, y)]}"
        elif y in (ymin, ymax):
            cell = "++" if x in (xmin, xmax) else "--"
        elif x == xmin:
            cell = "| "
        elif x == xmax:
            cell = " |"
        else:
            cell = "  "
        row.append(cell)
    print(f"{y:2} " + "".join(row))

ticks = [" "] * ((xmax - xmin + 1) * 2)
for x in range(xmin, xmax + 1, 10):
    label = str(x)
    start = (x - xmin) * 2 + (2 - len(label)) // 2
    ticks[start : start + len(label)] = label

print("   " + "".join(ticks))
print("Points: 1=(47, 30), 2=(29, 59), 3=(56, 35)")


distances = bfs(my_dict, "1625")

new_vertices = [
    (47, 30 + distances["1"]),
    (47, 30 - distances["1"]),
    (47 - distances["1"], 30),
    (47 + distances["1"], 30),
]


def points_in_square(vertices: list[tuple[int, int]]) -> list[tuple[int, int]]:
    min_x = min(x for x, y in vertices)
    max_x = max(x for x, y in vertices)
    min_y = min(y for x, y in vertices)
    max_y = max(y for x, y in vertices)

    return [(x, y) for y in range(min_y, max_y + 1) for x in range(min_x, max_x + 1)]


all_points = points_in_square(new_vertices)


def manhattan_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def draw_square(center: tuple[int, int], light_2026: tuple[int, int]) -> None:
    half_side = steps_from_center_to_vertices
    square_xmin, square_xmax = center[0] - half_side, center[0] + half_side
    square_ymin, square_ymax = center[1] - half_side, center[1] + half_side
    corners = {
        "bottom-left": (square_xmin, square_ymin),
        "top-left": (square_xmin, square_ymax),
        "top-right": (square_xmax, square_ymax),
        "bottom-right": (square_xmax, square_ymin),
    }
    points = {
        center: "@",
        light_2026: "*",
        (47, 30): "A",
        (29, 59): "B",
        (56, 35): "C",
    }

    grid_xmin = min(square_xmin, *(x for x, _ in points))
    grid_xmax = max(square_xmax, *(x for x, _ in points))
    grid_ymin = min(square_ymin, *(y for _, y in points))
    grid_ymax = max(square_ymax, *(y for _, y in points))

    print(f"\nSquare centered at {center}; half-side {half_side}")
    corner_text = ", ".join(f"{name}={coord}" for name, coord in corners.items())
    print(f"Corners: {corner_text}")
    for y in range(grid_ymax, grid_ymin - 1, -1):
        row = []
        for x in range(grid_xmin, grid_xmax + 1):
            if (x, y) in points:
                cell = f" {points[(x, y)]}"
            elif y in (square_ymin, square_ymax) and square_xmin <= x <= square_xmax:
                cell = "++" if x in (square_xmin, square_xmax) else "--"
            elif x == square_xmin and square_ymin < y < square_ymax:
                cell = "| "
            elif x == square_xmax and square_ymin < y < square_ymax:
                cell = " |"
            else:
                cell = "  "
            row.append(cell)
        print(f"{y:2} " + "".join(row))

    ticks = [" "] * ((grid_xmax - grid_xmin + 1) * 2)
    for x in range(grid_xmin, grid_xmax + 1):
        if x % 10 == 0:
            label = str(x)
            start = (x - grid_xmin) * 2 + (2 - len(label)) // 2
            ticks[start : start + len(label)] = label

    print("   " + "".join(ticks))
    print(
        f"Points: @=1625 at {center}, *=2026 at {light_2026}, "
        "A=(47, 30), B=(29, 59), C=(56, 35)"
    )


distances = bfs(my_dict, "2026")

print("distancesofnewlightfromcenter vertices and known coords")
print(distances["1625"])
print(distances["628"])
print(distances["1465"])
print(distances["1496"])
print(distances["1332"])

print(distances["1"])
print(distances["2"])
print(distances["3"])

new_vertices = [
    (29, 59 + distances["2"]),
    (29, 59 - distances["2"]),
    (29 - distances["2"], 59),
    (29 + distances["2"], 59),
]

all_points = points_in_square(new_vertices)
print("candidates for 2026")
for elem in all_points:
    if (
        manhattan_distance(elem, (47, 30)) == 44
        and manhattan_distance(elem, (29, 59)) == 7
        and manhattan_distance(elem, (56, 35)) == 48
    ):
        print(elem)


distances = bfs(my_dict, "1625")
# filtered = {key: value for key, value in my_dict.items() if value == something}
print("distances of center to known coords")
print(distances["1"])
print(distances["2"])
print(distances["3"])
new_vertices = [
    (47, 30 + distances["1"]),
    (47, 30 - distances["1"]),
    (47 - distances["1"], 30),
    (47 + distances["1"], 30),
]

all_points = points_in_square(new_vertices)
print("candidate centers, first two for first candidate, other two for other candidate")
for elem in all_points:
    if (
        manhattan_distance(elem, (47, 30)) == 23
        and manhattan_distance(elem, (29, 59)) == 24
        and manhattan_distance(elem, (56, 35)) == 27
    ):
        new_vertices = [
            (
                elem[0] + steps_from_center_to_vertices,
                elem[1] + steps_from_center_to_vertices,
            ),
            (
                elem[0] - steps_from_center_to_vertices,
                elem[1] + steps_from_center_to_vertices,
            ),
            (
                elem[0] - steps_from_center_to_vertices,
                elem[1] - steps_from_center_to_vertices,
            ),
            (
                elem[0] + steps_from_center_to_vertices,
                elem[1] - steps_from_center_to_vertices,
            ),
        ]
        check = {
            manhattan_distance((27, 54), new_vertices[0]),
            manhattan_distance((27, 54), new_vertices[1]),
            manhattan_distance((27, 54), new_vertices[2]),
            manhattan_distance((27, 54), new_vertices[3]),
        }
        if check == {35, 45, 61, 19}:
            print(elem)

        check = {
            manhattan_distance((34, 61), new_vertices[0]),
            manhattan_distance((34, 61), new_vertices[1]),
            manhattan_distance((34, 61), new_vertices[2]),
            manhattan_distance((34, 61), new_vertices[3]),
        }
        if check == {35, 45, 61, 19}:
            print(elem)


distances = bfs(my_dict, "1625")
filtered = {key: value for key, value in distances.items() if value == 1}
print(filtered)

print(manhattan_distance((27, 54), (30, 60)))
print(manhattan_distance((27, 54), (30, 58)))
print(manhattan_distance((27, 54), (28, 60)))
print(manhattan_distance((27, 54), (28, 58)))


print(manhattan_distance((34, 61), (30, 60)))
print(manhattan_distance((34, 61), (30, 58)))
print(manhattan_distance((34, 61), (28, 60)))
print(manhattan_distance((34, 61), (28, 58)))

print(nrows)

# draw_square((35, 41), (27, 54))
draw_square((40, 46), (27, 54))
draw_square((42, 48), (34, 61))
# draw_square((47, 53), (34, 61))

# only 40,46 with 2026 at 27, 54and 42, 48 with 2026 at 34, 61 possible


distances = bfs(my_dict, "3")
print(distances["1043"])
print(distances["187"])
print(distances["334"])
print(distances["137"])

print(manhattan_distance((56, 35), (40, 47)))
print(manhattan_distance((56, 35), (40, 45)))
print(manhattan_distance((56, 35), (39, 46)))
print(manhattan_distance((56, 35), (41, 46)))

print(manhattan_distance((56, 35), (42, 49)))
print(manhattan_distance((56, 35), (43, 48)))
print(manhattan_distance((56, 35), (42, 47)))
print(manhattan_distance((56, 35), (41, 48)))


distances = bfs(my_dict, "2026")
print(distances["628"])
print(distances["1465"])
print(distances["1496"])
print(distances["1332"])

# first case:bottom left628 top right1465 bottom right1496 top left1332
# second case: top right628 bottom left1465 bottom right1496 top left1332
distances = bfs(my_dict, "628")
distances = {key: value for key, value in distances.items() if value == 1}
print(distances)
distances = bfs(my_dict, "1092")
print(distances["1332"])
distances = bfs(my_dict, "859")
print(distances["1332"])

# top left has 1092 closer so it means 1092 is 1 above bottom left while 859 is 1 right of bottom left
#or at most 1092 is one left of top right and 859 is one down of top right

distances = bfs(my_dict, "2026")
print(distances["859"])

print(manhattan_distance((27,54), (42, 49)))
print(manhattan_distance((34, 61), (42, 49)))


distances = bfs(my_dict, "1")
print(distances["628"])
print(distances["1465"])
print(manhattan_distance((47, 30 ), (22, 28)))
print(manhattan_distance((47, 30 ), (20, 26)))
print(manhattan_distance((47, 30 ), (60, 66)))
print(manhattan_distance((47, 30 ), (62, 68)))
#this means 20 26 and 60 66 are respectively 628 and 1465 therefore 628 is bottom left and 1465 is top right

distances = bfs(my_dict, "2026")
print(distances["628"])
print(manhattan_distance((27,54 ), (20, 26)))
print(manhattan_distance((34, 61 ), (22, 28)))