from dataclasses import dataclass, field
from pathlib import Path

import aoc_utils

year = 2026
day = 7


aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"

puzzle_input = input_path.read_text(encoding="utf-8").splitlines()

known_points = {}

for line in puzzle_input:
    if line.find(" is at") != -1:
        elem, coord = line.split(" is at ")
        known_points[elem] = tuple(map(int, coord.split(",")))

for line in puzzle_input:
    if line.find(" is between ") != -1:
        elem = line.split(" is between ")[0]
        piece = line.split("between ")[1]
        secondpiece = piece.split(" and ")
        first, second = secondpiece[0], secondpiece[1]
        if first in known_points and second in known_points:
            a = known_points[first]
            b = known_points[second]
            known_points[elem] = tuple((v1 + v2) // 2 for v1, v2 in zip(a, b))


for line in puzzle_input:
    if line.find(" is +") != -1 or line.find(" is -") != -1:
        elem = line.split(" is ")[0]
        piece = line.split(" is ")[1]
        second = piece.split(" from ")

        if second[1] in known_points:
            start = known_points[second[1]]
            a = start
            b = tuple(map(int, second[0].split(",")))
            known_points[elem] = tuple(v1 + v2 for v1, v2 in zip(a, b))


import re

test = set()
visited = dict()


# dfs
def search(string):
    if string in visited:
        return
    else:
        visited[string] = True
        matches = [
            item
            for item in puzzle_input
            if item.startswith(string + " is ")
            or "from " + string in item
            or "is between " + string in item
            or "and " + string in item
        ]
        test.update(matches)
        for match in matches:
            capitals = re.findall(r"\b[A-Z]+\b", match)
            for capital in capitals:
                if capital != string and capital not in visited:
                    search(capital)


def is_rule_solvable(string, target):
    capitals = re.findall(r"\b[A-Z]+\b", string)
    for capital in capitals:
        if capital != target and capital not in known_points:
            return False
    return True


def solve_rule(string, target):
    if string.startswith(target + " is at ") == True:
        value = string.split("is at ")[1]
        mine = tuple(int(x) for x in value.split(","))
        known_points[target] = mine
        return mine
    elif "from" in string:
        capitals = re.findall(r"\b[A-Z]+\b", string)
        if string.startswith(target):
            start = known_points[capitals[1]]
            first_split = string.split("is ")[1]
            second_split = first_split.split(" from")[0]
            mine_split = tuple(int(x) for x in second_split.split(","))
            result = tuple(a + b for a, b in zip(start, mine_split))
            known_points[target] = result
            return result
        else:
            start = known_points[capitals[0]]
            first_split = string.split("is ")[1]
            second_split = first_split.split(" from")[0]
            mine_split = tuple(int(x) for x in second_split.split(","))
            result = tuple(a - b for a, b in zip(start, mine_split))
            known_points[target] = result
            return result
    else:
        capitals = re.findall(r"\b[A-Z]+\b", string)
        if capitals[0] == target:
            start = known_points[capitals[1]]
            end = known_points[capitals[2]]
            result = tuple((a + b) / 2 for a, b in zip(start, end))
            known_points[target] = result
            return result
        elif capitals[1] == target:
            start = known_points[capitals[0]]
            end = known_points[capitals[2]]
            result = tuple((2 * a - b) for a, b in zip(start, end))
            known_points[target] = result
            return result
        elif capitals[2] == target:
            start = known_points[capitals[0]]
            end = known_points[capitals[1]]
            result = tuple((2 * a - b) for a, b in zip(start, end))
            known_points[target] = result
            return result


search("SHOVEL")
for i in range(0, 10):
    for rule in test:
        capitals = re.findall(r"\b[A-Z]+\b", rule)
        for capital in capitals:
            if is_rule_solvable(rule, capital):
                outcome = solve_rule(rule, capital)
                if capital == "SHOVEL":
                    print(rule)
                    print(capital)
                    print(outcome)


test = set()
visited = dict()
search("X")
for i in range(0, 10000):
    for rule in test:
        capitals = re.findall(r"\b[A-Z]+\b", rule)
        for capital in capitals:
            if is_rule_solvable(rule, capital):
                outcome = solve_rule(rule, capital)
                if capital == "X":
                    print(rule)
                    print(capital)
                    print(outcome)
