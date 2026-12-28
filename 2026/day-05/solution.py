from dataclasses import dataclass, field
from pathlib import Path

import aoc_utils

year = 2026
day = 5


class CurrentValue:
    def __init__(self, value=None):
        self._current_value = value
        self.visited_items = {str(value)} if value is not None else set()
        self.button_presses = []

    @property
    def current_value(self):
        return self._current_value

    @current_value.setter
    def current_value(self, value):
        self._current_value = value

    def get_operation_result(self, operation):
        if not operation.startswith("[") or not operation.endswith("]"):
            raise ValueError(f"Invalid operation: {operation}")

        operation = operation[1:-1]
        current_value = str(self.current_value)

        if operation == "oct":
            result = format(int(current_value, 10), "o")
        elif "->" in operation:
            old, new = operation.split("->", 1)
            result = current_value.replace(old, new)
        elif operation.startswith("/"):
            divisor = int(operation[1:])
            result = str(int(current_value) // divisor)
        elif operation.startswith("*"):
            multiplier = int(operation[1:])
            result = str(int(current_value) * multiplier)
        elif operation == "bksp":
            if len(current_value) == 1:
                result = "0"
            else:
                result = current_value[:-1]
        elif current_value == "0":
            result = operation
        else:
            result = current_value + operation

        if len(result) > 4:
            return current_value
        return result

    def apply_operation(self, operation, visited_values):
        result = self.get_operation_result(operation)

        if result in self.visited_items or result in visited_values:
            return False

        visited_values.add(result)
        self.visited_items.add(result)
        self.current_value = result
        self.button_presses.append(operation)
        return True

    def is_worth_pursuing(self, operation, visited_values):
        result = self.get_operation_result(operation)
        return result not in self.visited_items and result not in visited_values

    def copy(self):
        copy = CurrentValue(self.current_value)
        copy.visited_items = set(self.visited_items)
        copy.button_presses = list(self.button_presses)
        return copy


aoc_utils.check_and_write(year=year, day=day)

DAY_DIR = Path(__file__).resolve().parent
input_path = DAY_DIR / "input.txt"


@dataclass
class CurrentValue:
    current_value: str = "0"
    visited_items: set[str] = field(default_factory=set)
    button_presses: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.visited_items.add(self.current_value)

    def get_operation_result(self, operation: str) -> str:
        if not operation.startswith("[") or not operation.endswith("]"):
            raise ValueError(f"Invalid operation: {operation}")

        operation = operation[1:-1]
        current_value = self.current_value

        if operation == "oct":
            result = format(int(current_value, 10), "o")
        elif "->" in operation:
            old, new = operation.split("->", 1)
            result = current_value.replace(old, new)
        elif operation.startswith("/"):
            result = str(int(current_value) // int(operation[1:]))
        elif operation.startswith("*"):
            result = str(int(current_value) * int(operation[1:]))
        elif operation == "bksp":
            result = current_value[:-1] if len(current_value) > 1 else "0"
        elif current_value == "0":
            result = operation
        else:
            result = current_value + operation

        return current_value if len(result) > 4 else result

    def apply_operation(self, operation: str, visited_values: set[str]) -> bool:
        result = self.get_operation_result(operation)
        if result in self.visited_items or result in visited_values:
            return False

        visited_values.add(result)
        self.visited_items.add(result)
        self.current_value = result
        self.button_presses.append(operation)
        return True

    def is_worth_pursuing(
        self, operation: str, visited_values: set[str]
    ) -> bool:
        result = self.get_operation_result(operation)
        return result not in self.visited_items and result not in visited_values

    def copy(self) -> "CurrentValue":
        return CurrentValue(
            self.current_value,
            self.visited_items.copy(),
            self.button_presses.copy(),
        )


def search(puzzle_input: list[str], max_presses: int | None = None) -> set[str]:
    start = CurrentValue()
    visited_values = {start.current_value}
    frontier = [start]
    presses = 0

    while frontier and (max_presses is None or presses < max_presses):
        next_frontier = []
        for instance in frontier:
            for operation in puzzle_input:
                if instance.is_worth_pursuing(operation, visited_values):
                    next_instance = instance.copy()
                    if next_instance.apply_operation(operation, visited_values):
                        next_frontier.append(next_instance)

        frontier = next_frontier
        presses += 1

    return visited_values


def part_one(puzzle_input: list[str]) -> int:
    return sum(map(int, search(puzzle_input, max_presses=3)))


def part_two(puzzle_input: list[str]) -> int:
    return sum(map(int, search(puzzle_input)))


if __name__ == "__main__":
    puzzle_input = input_path.read_text(encoding="utf-8").split()
    print(part_one(puzzle_input))
    print(part_two(puzzle_input))
