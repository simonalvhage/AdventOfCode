import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.append(str(HERE.parent))
from aoc_helper import DIRS4, DIRS8, DSU, InputReader, find, find_all, in_bounds, ints, neighbors, prod


def part1(data) -> int | None:
    result = None
    # Your solution here
    return result


def part2(data) -> int | None:
    result = None
    # Your solution here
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
