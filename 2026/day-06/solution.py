from collections import defaultdict, deque
from math import isqrt
from pathlib import Path

import aoc_utils

year = 2026
day = 6

aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
INPUT_PATH = DAY_DIR / "input.txt"

Coordinate = tuple[int, int]
Graph = dict[str, set[str]]

KNOWN_LIGHTS: dict[str, Coordinate] = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}
KNOWN_LABELS = {"1": "A", "2": "B", "3": "C"}


def parse_graph(lines: list[str]) -> Graph:
    """Build the undirected graph from the light connections."""
    graph: defaultdict[str, set[str]] = defaultdict(set)

    for line in lines:
        light, neighbors = line.split("-", maxsplit=1)
        for neighbor in neighbors.split(","):
            graph[light].add(neighbor)
            graph[neighbor].add(light)

    return dict(graph)


def shortest_path_distances(graph: Graph, start: str) -> dict[str, int]:
    """Return shortest-path lengths from start to every reachable light."""
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def manhattan_distance(first: Coordinate, second: Coordinate) -> int:
    return abs(first[0] - second[0]) + abs(first[1] - second[1])


def part_one(graph: Graph) -> tuple[str, list[str], int]:
    """Find the graph's center light and return it with the corner IDs."""
    width = isqrt(len(graph))
    if width * width != len(graph) or width % 2 == 0:
        raise ValueError("Expected an odd, square number of lights")

    # In this square grid, each corner has exactly two neighbors.
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    if len(corners) != 4:
        raise ValueError(f"Expected four corner lights, found {len(corners)}")

    # The center is width - 1 graph steps from each corner. This identifies
    # its light ID without using any of the later coordinate clues.
    side_length = width - 1
    corner_distances = [
        shortest_path_distances(graph, corner) for corner in corners
    ]
    centers = [
        light
        for light in graph
        if all(distances[light] == side_length for distances in corner_distances)
    ]
    if len(centers) != 1:
        raise ValueError(f"Expected one center light, found {centers}")

    return centers[0], corners, width // 2


def candidate_coordinates(
    distances: dict[str, int],
    known_coordinates: dict[str, Coordinate],
    half_side: int,
) -> list[Coordinate]:
    """Find grid coordinates matching graph distances to known lights."""
    min_x = min(x for x, _ in known_coordinates.values()) - half_side
    max_x = max(x for x, _ in known_coordinates.values()) + half_side
    min_y = min(y for _, y in known_coordinates.values()) - half_side
    max_y = max(y for _, y in known_coordinates.values()) + half_side

    return [
        (x, y)
        for y in range(min_y, max_y + 1)
        for x in range(min_x, max_x + 1)
        if all(
            manhattan_distance((x, y), known_coordinates[light]) == distances[light]
            for light in known_coordinates
        )
    ]


def square_corners(center: Coordinate, half_side: int) -> dict[str, Coordinate]:
    x, y = center
    return {
        "bottom-left": (x - half_side, y - half_side),
        "top-left": (x - half_side, y + half_side),
        "bottom-right": (x + half_side, y - half_side),
        "top-right": (x + half_side, y + half_side),
    }


def map_graph_corners(
    graph: Graph,
    graph_corners: list[str],
    coordinate_corners: dict[str, Coordinate],
) -> dict[str, str] | None:
    """Map graph corner IDs to named coordinate corners, if consistent."""
    mapping = {}
    for graph_corner in graph_corners:
        distances = shortest_path_distances(graph, graph_corner)
        matches = [
            name
            for name, coordinate in coordinate_corners.items()
            if all(
                manhattan_distance(coordinate, KNOWN_LIGHTS[light])
                == distances[light]
                for light in KNOWN_LIGHTS
            )
        ]
        if len(matches) != 1:
            return None
        mapping[graph_corner] = matches[0]

    if set(mapping.values()) != set(coordinate_corners):
        return None
    return mapping


def part_two(
    graph: Graph,
    center_id: str,
    graph_corners: list[str],
    half_side: int,
) -> tuple[Coordinate, Coordinate]:
    """Find the center and light 2026 coordinates from the landmark clues."""
    center_distances = shortest_path_distances(graph, center_id)
    possible_centers = candidate_coordinates(
        center_distances, KNOWN_LIGHTS, half_side
    )
    if not possible_centers:
        raise ValueError("No center coordinate matches the known light distances")
    print(f"Center coordinate candidates from A, B, and C: {possible_centers}")

    # A distance match alone can place a known light outside the proposed
    # square. Those center candidates are impossible and must be discarded.
    valid_centers: list[Coordinate] = []
    for center in possible_centers:
        min_x, max_x = center[0] - half_side, center[0] + half_side
        min_y, max_y = center[1] - half_side, center[1] + half_side
        outside = [
            KNOWN_LABELS[light]
            for light, (x, y) in KNOWN_LIGHTS.items()
            if not (min_x <= x <= max_x and min_y <= y <= max_y)
        ]
        if outside:
            print(
                f"Reject center {center}: "
                f"{', '.join(outside)} falls outside the square"
            )
        else:
            valid_centers.append(center)
    print(f"Squares containing all three known lights: {valid_centers}")

    distances_from_2026 = shortest_path_distances(graph, "2026")
    possible_2026 = candidate_coordinates(
        distances_from_2026, KNOWN_LIGHTS, half_side
    )
    print(f"2026 candidates from A, B, and C distances: {possible_2026}")

    # The three landmark distances leave multiple possible coordinates. For
    # each remaining center, map its graph corners using their landmark
    # distances, then use 2026-to-corner distances to resolve the ambiguity.
    valid_layouts: list[tuple[Coordinate, Coordinate]] = []
    for center in valid_centers:
        corners = square_corners(center, half_side)
        corner_mapping = map_graph_corners(graph, graph_corners, corners)
        if corner_mapping is None:
            print(f"Reject center {center}: its corner distances do not fit")
            continue

        print(f"Center {center} corner IDs: {corner_mapping}")
        for coordinate in possible_2026:
            if all(
                manhattan_distance(coordinate, corners[corner_mapping[corner]])
                == distances_from_2026[corner]
                for corner in graph_corners
            ):
                valid_layouts.append((center, coordinate))

    if len(valid_layouts) != 1:
        raise ValueError(
            "Expected one valid square and 2026 position, "
            f"found {valid_layouts}"
        )

    return valid_layouts[0]


def draw_square(
    center: Coordinate,
    light_2026: Coordinate,
    half_side: int,
    center_id: str,
) -> None:
    """Print the final square in the compact coordinate-grid style."""
    min_x, max_x = center[0] - half_side, center[0] + half_side
    min_y, max_y = center[1] - half_side, center[1] + half_side
    points = {
        coordinate: KNOWN_LABELS[light]
        for light, coordinate in KNOWN_LIGHTS.items()
    }
    points[center] = "@"
    points[light_2026] = "*"

    grid_min_x = min(min_x, *(x for x, _ in points))
    grid_max_x = max(max_x, *(x for x, _ in points))
    grid_min_y = min(min_y, *(y for _, y in points))
    grid_max_y = max(max_y, *(y for _, y in points))

    corner_text = ", ".join(
        f"{name}={coordinate}"
        for name, coordinate in square_corners(center, half_side).items()
    )
    print(f"\nSquare centered at {center}; corners: {corner_text}")

    for y in range(grid_max_y, grid_min_y - 1, -1):
        row = []
        for x in range(grid_min_x, grid_max_x + 1):
            if (x, y) in points:
                cell = f" {points[(x, y)]}"
            elif y in (min_y, max_y) and min_x <= x <= max_x:
                cell = "++" if x in (min_x, max_x) else "--"
            elif x == min_x and min_y < y < max_y:
                cell = "| "
            elif x == max_x and min_y < y < max_y:
                cell = " |"
            else:
                cell = "  "
            row.append(cell)
        print(f"{y:2} " + "".join(row))

    ticks = [" "] * ((grid_max_x - grid_min_x + 1) * 2)
    for x in range(grid_min_x, grid_max_x + 1):
        if x % 10 == 0:
            label = str(x)
            start = (x - grid_min_x) * 2 + (2 - len(label)) // 2
            ticks[start : start + len(label)] = label

    print("   " + "".join(ticks))
    print(
        f"Points: @={center_id} at {center}, *=2026 at {light_2026}, "
        "A=(47, 30), B=(29, 59), C=(56, 35)"
    )


def main() -> None:
    graph = parse_graph(INPUT_PATH.read_text(encoding="utf-8").splitlines())

    center_id, graph_corners, half_side = part_one(graph)
    print(f"Part 1: center light ID is {center_id}")

    center_coordinate, light_2026 = part_two(
        graph, center_id, graph_corners, half_side
    )
    print(f"Part 2: light 2026 is at {light_2026}")
    draw_square(center_coordinate, light_2026, half_side, center_id)


if __name__ == "__main__":
    main()
