import sys
from pathlib import Path
from typing import Optional, Any

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod

def calculate(instruction: str, value: int) -> int:
    instruction = instruction[1:-1]
    if instruction[0] == "*":
        return value * int(instruction[1:])
    elif instruction[0] == "/":
        return value // int(instruction[1:])
    elif "->" in instruction:
        a, b = instruction.split("->")
        return int(str(value).replace(a, b))
    elif instruction == "oct":
        return int(oct(value)[2:])
    elif instruction == "bksp":
        text = str(value)[:-1]
        if text == "":
            return 0
        return int(text)
    else:
        return int(str(value) + instruction)


def part1(data) -> int | None:
    buttons = data[0].split()
    reached = {0}
    for x in buttons:
        first = calculate(x, 0)
        reached.add(first)
        for y in buttons:
            second = calculate(y, first)
            reached.add(second)
            for z in buttons:
                third = calculate(z, second)
                reached.add(third)

    result = sum(reached)
    return result


def part2(data) -> int | None:
    buttons = data[0].split()
    reached = {0}
    while True:
        before = len(reached)
        for value in list(reached):
            for button in buttons:
                new = calculate(button, value)
                if new < 10000:
                    #can only store 4 digit
                    reached.add(new)
        if len(reached) == before:
            break

    result = sum(reached)
    return result


if __name__ == "__main__":
    reader = InputReader(HERE / "input.txt")
    # data = reader.lines()              # List of strings (default)
    # data = reader.integers()           # List of integers
    # data = reader.int_lines()          # All ints per line, e.g. [[1, 2, 3], ...]
    # data = reader.int_grid()           # 2D grid of single-digit ints
    # data = reader.char_grid()          # 2D grid of characters
    # data = reader.blocks()             # Groups separated by blank lines
    # data = reader.comma_separated_ints()  # Comma-separated integers
    data = reader.lines()

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
