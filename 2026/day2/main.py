import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(my_program) -> int | None:
    sum = 0
    waypoint = "roygbv"*10000
    current = (0, "r")
    for instruction in my_program:
        walk = 0
        while walk == 0 or current[1] != instruction:
            current = (current[0] + 1, waypoint[current[0] + 1])
            walk += 1
        sum += walk
    return sum


def part2(my_program) -> int | None:
    sum = 0
    waypoint = "roygbv"*10000
    current = (0, "r")
    left = list(my_program)
    while left:
        start = current
        best = (0, None, None)
        for instruction in set(left):
            walk = 0
            current = start
            while walk == 0 or current[1] != instruction:
                current = (current[0] + 1, waypoint[current[0] + 1])
                walk += 1
            best = max(best, (walk, instruction, current))
        walk, instruction, current = best
        left.remove(instruction)
        sum += walk
    return sum


if __name__ == "__main__":
    reader = InputReader(HERE / "input.txt")
    # data = reader.lines()              # List of strings (default)
    # data = reader.integers()           # List of integers
    # data = reader.int_lines()          # All ints per line, e.g. [[1, 2, 3], ...]
    # data = reader.int_grid()           # 2D grid of single-digit ints
    # data = reader.char_grid()          # 2D grid of characters
    # data = reader.blocks()             # Groups separated by blank lines
    # data = reader.comma_separated_ints()  # Comma-separated integers
    data = reader.lines()[0]

    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
